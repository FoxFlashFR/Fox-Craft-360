// Bruitages (synthese) et musique (ogg, mp3, wav, flac). Fox Craft 360, FoxFlashFR.
#pragma once
#include <SDL3/SDL.h>
#include <atomic>
#include <cmath>
#include <cstring>
#include <mutex>
#include <string>
#include <thread>
#include <vector>
#define STB_VORBIS_HEADER_ONLY
#include "tiers/stb/stb_vorbis.c"
#define DR_MP3_IMPLEMENTATION
#include "tiers/dr_libs/dr_mp3.h"
#define DR_WAV_IMPLEMENTATION
#include "tiers/dr_libs/dr_wav.h"
#define DR_FLAC_IMPLEMENTATION
#include "tiers/dr_libs/dr_flac.h"

namespace son {
enum { kBouge, kOk, kRetour, kRegle, kNon, kJouer, kNb };
struct Piste { std::vector<int16_t> pcm; int hz = 44100, voies = 2; std::string nom; };
static SDL_AudioDeviceID g_dev;
static SDL_AudioStream *g_voix[8], *g_mus;
static std::vector<float> g_eff[kNb];
static std::mutex g_v;
static Piste g_piste;
static size_t g_pos;
static float g_volEff = .7f, g_volMus = .5f, g_fondu = 0, g_vise = 1;
static std::atomic<bool> g_charge{false}, g_rate{false};

inline void Note(std::vector<float>& b, float t, float f, float d, float v, float carre = .35f, float glisse = 0) {
  const int R = 44100, i0 = int(t * R), n = int(d * R);
  if (int(b.size()) < i0 + n) b.resize(i0 + n);
  double ph = 0;
  for (int i = 0; i < n; ++i) {
    const float x = float(i) / n, e = std::min(1.f, i / 90.f) * std::pow(1 - x, 1.8f);
    ph += (f * (1 + glisse * x)) / R;
    const double s = std::sin(6.28318530718 * ph);
    b[i0 + i] += float((1 - carre) * s + carre * std::tanh(s * 6)) * e * v;
  }
}
inline void Creer() {
  Note(g_eff[kBouge], 0, 880, .045f, .22f, .5f);
  Note(g_eff[kOk], 0, 660, .06f, .28f, .5f), Note(g_eff[kOk], .055f, 990, .13f, .3f, .4f);
  Note(g_eff[kRetour], 0, 620, .06f, .26f, .5f), Note(g_eff[kRetour], .055f, 415, .12f, .26f, .4f);
  Note(g_eff[kRegle], 0, 1175, .035f, .2f, .3f), Note(g_eff[kRegle], .03f, 1318, .05f, .16f, .2f);
  Note(g_eff[kNon], 0, 180, .12f, .3f, .7f, -.2f);
  const float acc[] = {293.66f, 440, 587.33f, 739.99f, 880};
  for (int i = 0; i < 5; ++i) Note(g_eff[kJouer], i * .075f, acc[i], .7f - i * .04f, .2f, .15f);
}
inline void SDLCALL Musique(void*, SDL_AudioStream* s, int besoin, int) {
  static std::vector<int16_t> t;
  std::lock_guard<std::mutex> l(g_v);
  const size_t n = size_t(besoin) / 2 + 2;
  t.assign(n & ~size_t(1), 0);
  if (!g_piste.pcm.empty())
    for (auto& x : t) x = g_piste.pcm[g_pos++], g_pos %= g_piste.pcm.size();
  SDL_PutAudioStreamData(s, t.data(), int(t.size() * 2));
}
inline bool Ouvrir() {
  if (!SDL_InitSubSystem(SDL_INIT_AUDIO)) return false;
  g_dev = SDL_OpenAudioDevice(SDL_AUDIO_DEVICE_DEFAULT_PLAYBACK, nullptr);
  if (!g_dev) return false;
  Creer();
  SDL_AudioSpec f = {SDL_AUDIO_F32, 1, 44100}, m = {SDL_AUDIO_S16, 2, 44100};
  for (auto& v : g_voix) v = SDL_CreateAudioStream(&f, nullptr), SDL_BindAudioStream(g_dev, v);
  g_mus = SDL_CreateAudioStream(&m, nullptr);
  SDL_SetAudioStreamGain(g_mus, 0);
  SDL_SetAudioStreamGetCallback(g_mus, Musique, nullptr);
  SDL_BindAudioStream(g_dev, g_mus);
  return true;
}
inline void Jouer(int i) {
  static int k;
  if (!g_dev || g_volEff <= 0) return;
  SDL_AudioStream* s = g_voix[k++ % 8];
  SDL_ClearAudioStream(s);
  SDL_SetAudioStreamGain(s, g_volEff * g_volEff);
  SDL_PutAudioStreamData(s, g_eff[i].data(), int(g_eff[i].size() * 4));
  SDL_FlushAudioStream(s);
}
inline bool Decoder(const std::vector<uint8_t>& o, Piste& p) {
  unsigned v = 0, hz = 0;
  uint64_t n = 0;
  int16_t* d = nullptr;
  int vv = 0, hh = 0;
  int k = stb_vorbis_decode_memory(o.data(), int(o.size()), &vv, &hh, &d);
  if (k > 0) {
    p.pcm.assign(d, d + size_t(k) * vv), v = vv, hz = hh;
    free(d);
  } else {
    drwav_uint64 a = 0;
    if ((d = drwav_open_memory_and_read_pcm_frames_s16(o.data(), o.size(), &v, &hz, &a, nullptr))) n = a, p.pcm.assign(d, d + n * v), drwav_free(d, nullptr);
    else if ((d = drflac_open_memory_and_read_pcm_frames_s16(o.data(), o.size(), &v, &hz, &a, nullptr))) n = a, p.pcm.assign(d, d + n * v), drflac_free(d, nullptr);
    else {
      drmp3_config c = {};
      if (!(d = drmp3_open_memory_and_read_pcm_frames_s16(o.data(), o.size(), &c, &a, nullptr)) || !a) return false;
      v = c.channels, hz = c.sampleRate, p.pcm.assign(d, d + a * v), drmp3_free(d, nullptr);
    }
  }
  if (p.pcm.empty() || !v || !hz) return false;
  if (v != 2) {  // tout en stereo
    std::vector<int16_t> s(p.pcm.size() / v * 2);
    for (size_t i = 0; i < s.size() / 2; ++i) s[2 * i] = p.pcm[i * v], s[2 * i + 1] = p.pcm[i * v + (v > 1 ? 1 : 0)];
    p.pcm.swap(s);
  }
  p.hz = int(hz);
  return true;
}
// Charge un morceau sans figer l'ecran ; en cas d'echec, le morceau en cours continue.
inline void Charger(std::vector<uint8_t> o, std::string nom) {
  if (g_charge.exchange(true)) return;
  std::thread([o = std::move(o), nom] {
    Piste p;
    g_rate = !Decoder(o, p);
    if (!g_rate) {
      p.nom = nom;
      std::lock_guard<std::mutex> l(g_v);
      g_piste = std::move(p), g_pos = 0;
      SDL_AudioSpec m = {SDL_AUDIO_S16, 2, g_piste.hz};
      if (g_mus) SDL_SetAudioStreamFormat(g_mus, &m, nullptr);
    }
    g_charge = false;
  }).detach();
}
inline void Avancer(float dt) {  // fondus
  const float v = g_vise * g_volMus * g_volMus;
  g_fondu += (v - g_fondu) * std::min(1.f, dt * 2.5f);
  if (g_mus) SDL_SetAudioStreamGain(g_mus, g_fondu < .0005f ? 0 : g_fondu);
}
}  // namespace son
