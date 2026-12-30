// Fox Craft 360, TU75 : ecrans du jeu affiches en ce moment. Dans cette version les menus sont des objets « UIScene »,
// dessines un par un a chaque image par la meme fonction : on note ici qui passe (voir main.cpp).
#pragma once
#include <atomic>
#include <cstdint>
namespace mc360 { namespace ecrans {
enum : uint8_t { kDecor = 0, kMenu = 1, kCases = 2 };  // affichage seul, menu, ecran a cases (coffre, inventaire...)
struct Nom { uint32_t vt; uint8_t genre; const char* n; };
inline constexpr Nom kNoms[] = {
    {0x820AD864, 0, "*Chat"},
    {0x820ADC54, 0, "*DebugUIConsole"},
    {0x820ACD8C, 0, "*DebugUIMarketingGuide"},
    {0x820AD02C, 0, "*Logo"},
    {0x820ACE5C, 0, "*MenuBackground"},
    {0x820AD1E4, 0, "*Panorama"},
    {0x820ADA54, 0, "*PressStartToPlay"},
    {0x820AD0FC, 0, "*Tooltips"},
    {0x820ADB54, 0, "*TutorialPopup"},
    {0x820B6E7C, 2, "AbstractContainerMenu"},
    {0x820B702C, 2, "AnvilMenu"},
    {0x820B81BC, 2, "BeaconMenu"},
    {0x820B713C, 1, "BiomePreviewMenu"},
    {0x820B83EC, 2, "BrewingStandMenu"},
    {0x820B85B4, 2, "ClassicCraftingMenu"},
    {0x820B872C, 2, "CommandBlockMenu"},
    {0x820B72AC, 1, "ConnectingProgress"},
    {0x820B8884, 2, "ContainerMenu"},
    {0x820B73A4, 1, "ControlsMenu"},
    {0x820B8A04, 1, "CraftingMenu"},
    {0x820BA3DC, 1, "CreateWorldMenu"},
    {0x820B8D8C, 2, "CreativeMenu"},
    {0x820B8EFC, 1, "Credits"},
    {0x820B758C, 1, "DLCMainMenu"},
    {0x820B767C, 1, "DLCOffersMenu"},
    {0x820B748C, 1, "DeathMenu"},
    {0x820B904C, 2, "DispenserMenu"},
    {0x820B776C, 1, "EULA"},
    {0x820B91BC, 2, "EnchantingMenu"},
    {0x820B92D4, 1, "EndPoem"},
    {0x820B785C, 1, "FullscreenProgress"},
    {0x820B9424, 2, "FurnaceMenu"},
    {0x820B792C, 1, "GameModeScoreboardMenu"},
    {0x820B9BC4, 0, "HUD"},
    {0x820B7ABC, 1, "HelpAndOptionsMenu"},
    {0x820B95D4, 2, "HopperMenu"},
    {0x820B9734, 2, "HorseInventoryMenu"},
    {0x820B985C, 1, "HowToPlay"},
    {0x820B9AEC, 1, "HowToPlayMenu"},
    {0x820B9FC4, 1, "InGameHostOptionsMenu"},
    {0x820B7BFC, 1, "InGameInfoMenu"},
    {0x820BA0A4, 1, "InGamePlayerOptionsMenu"},
    {0x820BA2FC, 1, "InGameSettingsListMenu"},
    {0x820B9D2C, 1, "Intro"},
    {0x820B7D64, 2, "InventoryMenu"},
    {0x820B9E0C, 1, "JoinMenu"},
    {0x820B7E7C, 1, "Keyboard"},
    {0x820B9EF4, 1, "LanguageSelector"},
    {0x820BA194, 1, "LaunchMoreOptionsMenu"},
    {0x820B7FEC, 1, "LeaderboardsMenu"},
    {0x820C2F44, 1, "LoadCreateJoinMenu"},
    {0x820C435C, 1, "LoadMenu"},
    {0x820C3A94, 1, "MainMenu"},
    {0x820C30BC, 1, "MapSelectMenu"},
    {0x820C3C24, 1, "MapVoteMenu"},
    {0x820C0FE4, 1, "MessageBox"},
    {0x820C10B4, 1, "NewUpdateMessage"},
    {0x820C29F4, 1, "PauseMenu"},
    {0x820C318C, 1, "QuadrantSignin"},
    {0x820C1184, 1, "ReinstallMenu"},
    {0x820C1254, 0, "SaveMessage"},
    {0x820C1324, 1, "SettingsListMenu"},
    {0x820C13F4, 1, "SettingsMenu"},
    {0x820C2E74, 1, "SignEntryMenu"},
    {0x820C3D3C, 1, "SkinSelectMenu"},
    {0x820C400C, 1, "SuperFlatEditLayer"},
    {0x820C415C, 1, "SuperFlatMenu"},
    {0x820C3984, 1, "SuperFlatPresets"},
    {0x820C3424, 1, "TeleportMenu"},
    {0x820C382C, 1, "TradingMenu"},
    {0x820C14CC, 1, "TrialExitUpsell"},
    {0x820C332C, 1, "WritableBookMenu"},
};
struct Un { std::atomic<uint32_t> scene{0}, vt{0}; std::atomic<uint64_t> image{0}, ordre{0}; };
inline Un g_un[48];
inline std::atomic<uint64_t> g_image{10}, g_ordre{0};
// Appelee par le jeu quand un ecran se dessine. Le meme ecran qui repasse = une nouvelle image.
inline void Vu(uint32_t scene, uint32_t vt) {
  Un* libre = nullptr;
  uint64_t im = g_image.load(std::memory_order_relaxed);
  const uint64_t ordre = ++g_ordre;
  for (auto& u : g_un) {
    if (u.scene.load(std::memory_order_relaxed) == scene && u.vt.load(std::memory_order_relaxed) == vt) {
      if (u.image.load(std::memory_order_relaxed) == im) g_image.store(++im, std::memory_order_relaxed);
      u.image.store(im, std::memory_order_relaxed);
      u.ordre.store(ordre, std::memory_order_relaxed);
      return;
    }
    if (!libre && u.image.load(std::memory_order_relaxed) + 4 < im) libre = &u;
  }
  if (libre) libre->scene = scene, libre->vt = vt, libre->image = im, libre->ordre = ordre;
}
inline bool Vivant(const Un& u) { const uint64_t i = u.image.load(std::memory_order_relaxed); return i && i + 2 >= g_image.load(std::memory_order_relaxed); }
inline const Nom* Fiche(uint32_t vt) { for (auto& k : kNoms) if (k.vt == vt) return &k; return nullptr; }
inline const char* NomDe(uint32_t vt) { for (auto& k : kNoms) if (k.vt == vt) return k.n; return "?"; }
}}  // namespace mc360::ecrans
