// mc360 - ReXGlue Recompiled Project

#include <chrono>
#include <thread>

#include "generated/default/mc360_init.h"

#include <rex/ui/presenter.h>
#include "mc360_app.h"
#include "mc360_map.h"
#include "mc360_perf.h"
#include "mc360_ecrans.h"

#if defined(_WIN32)
#ifndef NOMINMAX
#define NOMINMAX
#endif
#ifndef WIN32_LEAN_AND_MEAN
#define WIN32_LEAN_AND_MEAN
#endif
#include <windows.h>
namespace {
// The window and taskbar icon: SDL takes it from the exe's icon resource 1
// when these are set. Through the environment, so every SDL copy sees it.
struct Mc360WindowIcon {
  Mc360WindowIcon() {
    SetEnvironmentVariableA("SDL_WINDOWS_INTRESOURCE_ICON", "1");
    SetEnvironmentVariableA("SDL_WINDOWS_INTRESOURCE_ICON_SMALL", "1");
  }
} g_mc360_window_icon;
}  // namespace
#endif


// Number keys pick a hotbar slot directly (mc360_input.h). Settings, so they
// can be rebound in-game (F4 > Input/Keybinds/Hotbar) or in mc360.toml.
REXCVAR_DEFINE_BOOL(fox_souris_inverse, false, "Input", "Inverser haut et bas a la souris");
REXCVAR_DEFINE_STRING(keybind_hotbar_1, "1", "Input/Keybinds/Hotbar", "Hotbar slot 1");
REXCVAR_DEFINE_STRING(keybind_hotbar_2, "2", "Input/Keybinds/Hotbar", "Hotbar slot 2");
REXCVAR_DEFINE_STRING(keybind_hotbar_3, "3", "Input/Keybinds/Hotbar", "Hotbar slot 3");
REXCVAR_DEFINE_STRING(keybind_hotbar_4, "4", "Input/Keybinds/Hotbar", "Hotbar slot 4");
REXCVAR_DEFINE_STRING(keybind_hotbar_5, "5", "Input/Keybinds/Hotbar", "Hotbar slot 5");
REXCVAR_DEFINE_STRING(keybind_hotbar_6, "6", "Input/Keybinds/Hotbar", "Hotbar slot 6");
REXCVAR_DEFINE_STRING(keybind_hotbar_7, "7", "Input/Keybinds/Hotbar", "Hotbar slot 7");
REXCVAR_DEFINE_STRING(keybind_hotbar_8, "8", "Input/Keybinds/Hotbar", "Hotbar slot 8");
REXCVAR_DEFINE_STRING(keybind_hotbar_9, "9", "Input/Keybinds/Hotbar", "Hotbar slot 9");
REXCVAR_DEFINE_STRING(keybind_sprint, "Control", "Input/Keybinds/Java",
                      "Sprint (held with forward; the game's double-tap forward)");

#if defined(__ANDROID__)
REXCVAR_DEFINE_BOOL(performance_hints, true, "GPU",
                    "Keep the game's main threads on fast cores and ask Android for the speed "
                    "60 frames a second needs");
#endif

#ifdef FOX_TU75  // memes fonctions, autres adresses
#define FOX_PIX sub_82B5E1F8
#define FOX_PIX_JEU __imp__sub_82B5E1F8
#define FOX_ATTENTE sub_82B6D480
#define FOX_ATTENTE_JEU __imp__sub_82B6D480
#else
#define FOX_PIX sub_8240FF90
#define FOX_PIX_JEU __imp__sub_8240FF90
#define FOX_ATTENTE sub_824308D8
#define FOX_ATTENTE_JEU __imp__sub_824308D8
#endif

#ifndef FOX_TU75
// The game's step for one frame, from its main loop. The second screen's map is
// read first, while nothing else on this thread is under way (mc360_map.h).
extern "C" REX_FUNC(__imp__sub_82274C48);
extern "C" REX_FUNC(sub_82274C48) {
#if defined(__ANDROID__)
  static mc360::perf::FramePacer pacer;
  pacer.Frame();
#endif
  mc360::map::Poll(ctx, base);
  __imp__sub_82274C48(ctx, base);
}
#endif

// The Xbox 360 SDK's PIX named-event call is compiled into the retail game. It
// formats the event text on every call, then drops it unless a PIX capture has
// registered a callback, which never happens here. The chunk builder calls it
// constantly (~10% of that thread), so skip the formatting when nothing would
// receive it.
extern "C" REX_FUNC(FOX_PIX) {
#ifdef FOX_TU75
  const uint32_t pix_callbacks = REX_LOAD_U32(0x82000688);
#else
  const uint32_t pix_callbacks = REX_LOAD_U32(0x82000A04);
#endif
  if (!pix_callbacks || !REX_LOAD_U32(pix_callbacks)) {
    return;
  }
  FOX_PIX_JEU(ctx, base);
}

#ifndef FOX_TU75
// Constructor of a small object made while a world loads. It asks a global
// (0x82C65568 +4) for an object through vtable slot 12 and uses the answer
// without a check. With unlucky timing the loading thread gets here before
// that object exists: it then read address 0 for ever, and the loading screen
// never ended. Give the other thread the time to finish.
extern "C" REX_FUNC(__imp__sub_826A2178);
extern "C" REX_FUNC(sub_826A2178) {
  constexpr uint32_t kGlobal = 0x82C65568 + 4;
  for (int tries = 0; tries < 1000; ++tries) {
    const uint32_t owner = REX_LOAD_U32(kGlobal);
    if (owner) {
      PPCContext probe = ctx;
      probe.r1.u32 -= 512;  // below this function's frame
      probe.r3.u64 = owner;
      const uint32_t getter = REX_LOAD_U32(REX_LOAD_U32(owner) + 48);
      PPCContext& saved = ctx;
      {
        PPCContext& ctx = probe;
        REX_CALL_INDIRECT_FUNC(getter);
      }
      (void)saved;
      if (probe.r3.u32) {
        if (tries) REXLOG_INFO("world loading: waited {} ms for the game", tries * 10);
        break;
      }
    }
    std::this_thread::sleep_for(std::chrono::milliseconds(10));
  }
  __imp__sub_826A2178(ctx, base);
}
#endif

// Direct3D's spin-wait step, which every loop that waits for the GPU (fences,
// ring buffer space) calls between checks. On the console it paused the
// hardware thread with db16cyc delays, which do nothing when recompiled, so
// the main thread spun a performance core at full power for up to half of
// every frame - heat that made the phone throttle within minutes. Sleep
// briefly before each check instead; the GPU's progress is still noticed
// within a fraction of a millisecond.
extern "C" REX_FUNC(FOX_ATTENTE) {
#if defined(_WIN32)
  rex::thread::Sleep(std::chrono::microseconds(100));
#else
  std::this_thread::sleep_for(std::chrono::microseconds(50));
#endif
  FOX_ATTENTE_JEU(ctx, base);
}

// Vrai ultrawide : le jeu construit sa perspective pour un ecran 16:9. On l'elargit ici plutot qu'a l'affichage,
// pour qu'il dessine aussi les morceaux du monde visibles sur les cotes (angle vertical, format, plan proche, plan loin).
#ifdef FOX_TU75
#define FOX_PERSPECTIVE sub_82A1D5F0
#define FOX_PERSPECTIVE_JEU __imp__sub_82A1D5F0
#else
#define FOX_PERSPECTIVE sub_826519B8
#define FOX_PERSPECTIVE_JEU __imp__sub_826519B8
#endif
extern "C" REX_FUNC(FOX_PERSPECTIVE_JEU);
extern "C" REX_FUNC(FOX_PERSPECTIVE) {
  const float rapport = rex::ui::FoxRapport();
  // 1,78 : plein ecran ou quart d'ecran ; 3,56 : deux joueurs l'un sur l'autre ; 0,89 : cote a cote.
  const double f = ctx.f2.f64;
  if (rapport > 1.0f && (f > 1.7 && f < 1.85 || f > 3.4 && f < 3.7 || f > 0.85 && f < 0.93)) ctx.f2.f64 = double(float(ctx.f2.f64 * rapport));
  FOX_PERSPECTIVE_JEU(ctx, base);
}

#ifdef FOX_TU75
// Dessin d'un ecran du jeu (menus, coffres...) : la fonction commune, et celle de l'affichage en partie.
extern "C" REX_FUNC(__imp__sub_8277EC70);
extern "C" REX_FUNC(sub_8277EC70) {
  mc360::ecrans::Vu(ctx.r3.u32, REX_LOAD_U32(ctx.r3.u32));
  __imp__sub_8277EC70(ctx, base);
}
extern "C" REX_FUNC(__imp__sub_82786EC8);
extern "C" REX_FUNC(sub_82786EC8) {
  mc360::ecrans::Vu(ctx.r3.u32 + 1, REX_LOAD_U32(ctx.r3.u32));
  __imp__sub_82786EC8(ctx, base);
}
#endif

REX_DEFINE_APP(mc360, Mc360App::Create)
