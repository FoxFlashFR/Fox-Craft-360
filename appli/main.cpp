// Fox Craft 360 (FoxFlashFR) : l'application. Plein ecran, a la manette, au clavier ou a la souris.
#include "../sdk/include/rex/system/fox_lien.h"  // en premier : winsock2 avant windows
#include <cmath>
#include <imgui.h>
#include <backends/imgui_impl_sdl3.h>
#include <backends/imgui_impl_sdlrenderer3.h>
#include "base.h"
#include "son.h"
#define STB_IMAGE_IMPLEMENTATION
#define STBI_WINDOWS_UTF8
#include "tiers/stb/stb_image.h"
#define STB_IMAGE_WRITE_IMPLEMENTATION
#define STBIW_WINDOWS_UTF8
#include "tiers/stb/stb_image_write.h"
#ifdef _WIN32
#include "prep_win.h"
#include "nv.h"
#include <d3d11.h>
#include <dxgi.h>
#else
#include <unistd.h>
#endif
#ifdef FOX_PUBLIC
#define FOX_MENTION_FR "Ce programme ne contient aucun morceau du jeu : il est traduit et fabriqu\xC3\xA9 sur ton PC, \xC3\xA0 partir de ton propre disque. Le jeu fabriqu\xC3\xA9 est pour toi, ne le partage pas"
#define FOX_MENTION_EN "This program contains no part of the game: it is translated and built on your PC from your own disc. The built game is for you only, don't share it"
#else
#define FOX_MENTION_FR "Le jeu est traduit en programme Windows \xC3\xA0 partir de ton propre disque. Ce programme contient donc des morceaux de ton jeu : garde-le pour toi"
#define FOX_MENTION_EN "The game is translated into a Windows program from your own disc. This program therefore contains parts of your game: keep it to yourself"
#endif
static const char* kNumero = "19";
extern "C" { extern const unsigned char don_mono[], don_ps[], don_theme[], don_packs[], don_rl[]; extern const unsigned don_mono_n, don_ps_n, don_theme_n, don_packs_n, don_rl_n; }

// ---------------------------------------------------------------- etat
static SDL_Window* g_w; static SDL_Renderer* g_r; static ImFont *g_mono, *g_titre; static float u = 1, W = 1280, g_dt = 1 / 60.f; static double g_t;
static S g_dos; static Ini I; static Toml R; static bool g_fin; static ImDrawList* D;
static void Son(int i) { son::Jouer(i); }
struct Entree { bool haut, bas, gauche, droite, ok, retour, x, y, start, lb, rb, clic, bouge, tenu; ImVec2 p; float molette, rx, ry, lt, rt; S texte; bool effacer; } E;
static bool g_modal;  // une fenetre est au-dessus : la page ne reagit plus
static int g_page = 0, g_ligne = 0; static bool g_dansPage = false; static float g_change = 0;

// ---------------------------------------------------------------- manettes
struct Pad { SDL_Gamepad* g; SDL_JoystickID id; }; static std::vector<Pad> g_pads; static int g_dernier = 0;  // 0 clavier, 1 Xbox, 2 PlayStation, 3 Switch
static int Famille(SDL_Gamepad* g) { switch (SDL_GetGamepadType(g)) { case SDL_GAMEPAD_TYPE_PS3: case SDL_GAMEPAD_TYPE_PS4: case SDL_GAMEPAD_TYPE_PS5: return 2; case SDL_GAMEPAD_TYPE_NINTENDO_SWITCH_PRO: case SDL_GAMEPAD_TYPE_NINTENDO_SWITCH_JOYCON_LEFT: case SDL_GAMEPAD_TYPE_NINTENDO_SWITCH_JOYCON_RIGHT: case SDL_GAMEPAD_TYPE_NINTENDO_SWITCH_JOYCON_PAIR: return 3; default: return 1; } }
static const char* NomFamille(int f) { return f == 2 ? "PlayStation" : f == 3 ? "Nintendo Switch" : f == 1 ? "Xbox" : T("Clavier", "Keyboard"); }
// Boutons, dans l'ordre du moteur : a b x y lb rb lt rt l3 r3 back start
static const char* kBout[12] = {"a", "b", "x", "y", "lb", "rb", "lt", "rt", "l3", "r3", "back", "start"};
static const char* Etiquette(int b, int f) { static const char* t[3][12] = {{"A", "B", "X", "Y", "LB", "RB", "LT", "RT", "L3", "R3", "View", "Menu"}, {"Croix", "Rond", "Carr\xC3\xA9", "Triangle", "L1", "R1", "L2", "R2", "L3", "R3", "Share", "Options"}, {"A", "B", "X", "Y", "L", "R", "ZL", "ZR", "L3", "R3", "-", "+"}}; static const char* e[4] = {"Cross", "Circle", "Square", "Triangle"}; if (f == 2 && b < 4 && !g_fr) return e[b]; return t[f == 2 ? 1 : f == 3 ? 2 : 0][b]; }
// Nintendo : A est a droite et X en haut ; on raisonne par lettre, comme dans le jeu.
static bool Nintendo(SDL_Gamepad* g) { auto t = SDL_GetGamepadType(g); return t >= SDL_GAMEPAD_TYPE_NINTENDO_SWITCH_PRO && t <= SDL_GAMEPAD_TYPE_NINTENDO_SWITCH_JOYCON_PAIR; }
static int Lettre(SDL_Gamepad* g, int i) { return i < 4 && Nintendo(g) ? i ^ 1 : i; }
static int BoutonPresse(SDL_Gamepad* g) { static const SDL_GamepadButton k[12] = {SDL_GAMEPAD_BUTTON_SOUTH, SDL_GAMEPAD_BUTTON_EAST, SDL_GAMEPAD_BUTTON_WEST, SDL_GAMEPAD_BUTTON_NORTH, SDL_GAMEPAD_BUTTON_LEFT_SHOULDER, SDL_GAMEPAD_BUTTON_RIGHT_SHOULDER, SDL_GAMEPAD_BUTTON_INVALID, SDL_GAMEPAD_BUTTON_INVALID, SDL_GAMEPAD_BUTTON_LEFT_STICK, SDL_GAMEPAD_BUTTON_RIGHT_STICK, SDL_GAMEPAD_BUTTON_BACK, SDL_GAMEPAD_BUTTON_START}; for (int i = 0; i < 12; ++i) if (i == 6 || i == 7 ? SDL_GetGamepadAxis(g, i == 6 ? SDL_GAMEPAD_AXIS_LEFT_TRIGGER : SDL_GAMEPAD_AXIS_RIGHT_TRIGGER) > 16000 : SDL_GetGamepadButton(g, k[i])) return Lettre(g, i); return -1; }

// ---------------------------------------------------------------- dessin
// La police des titres n'a pas de vraies majuscules accentuees : ces titres-la passent dans l'autre.
static bool Accent(const S& s) { for (size_t i = 0; i + 1 < s.size(); ++i) if ((unsigned char)s[i] == 0xc3 && (unsigned char)s[i + 1] < 0x9f) return true; return false; }
static ImU32 C(unsigned c, float a = 1) { return IM_COL32(c >> 16 & 255, c >> 8 & 255, c & 255, int(std::clamp(a, 0.f, 1.f) * 255)); }
static void Rect(float x, float y, float l, float h, ImU32 c) { D->AddRectFilled({std::floor(x * u), std::floor(y * u)}, {std::floor((x + l) * u), std::floor((y + h) * u)}, c); }
static ImVec2 Taille(const S& s, float t, bool titre = false, float larg = 0) { if (titre && Accent(s)) titre = false, t *= 1.3f; ImFont* f = titre ? g_titre : g_mono; ImVec2 v = f->CalcTextSizeA(t * u, FLT_MAX, larg * u, s.c_str()); return {v.x / u, v.y / u}; }
// h : 0 gauche, 1 centre, 2 droite. Rend la largeur.
static float Txt(float x, float y, const S& s, float t, ImU32 c, int h = 0, bool titre = false, float larg = 0, bool ombre = true) {
  if (titre && s == "SUCC\xC3\x88S") { const float w = Txt(x, y, "SUCCES", t, c, h, true, larg, ombre), q = w / 48, ax = (h == 1 ? x - w / 2 : h == 2 ? x - w : x) + w * 4 / 6; Rect(ax + 2 * q, y - 2.2f * q, 2 * q, q, c); Rect(ax + 3 * q, y - 1.2f * q, 2 * q, q, c); return w; }  // accent dessine : la police du titre n'en a pas
  if (titre && Accent(s)) titre = false, t *= 1.3f, y -= t * .1f; ImVec2 m = Taille(s, t, titre, larg); if (h == 1) x -= m.x / 2; if (h == 2) x -= m.x; ImFont* f = titre ? g_titre : g_mono; ImVec2 p(std::floor(x * u), std::floor(y * u)); float o = std::max(1.f, std::floor(t * u / 11));
  if (ombre) D->AddText(f, t * u, {p.x + o, p.y + o}, IM_COL32(12, 9, 16, (c >> 24) * 3 / 4), s.c_str(), 0, larg * u); D->AddText(f, t * u, p, c, s.c_str(), 0, larg * u); return m.x; }
static S Coupe(S s, float t, float larg) { if (Taille(s, t).x <= larg) return s; while (!s.empty() && Taille(s + "\xE2\x80\xA6", t).x > larg) OterLettre(s); return s + "\xE2\x80\xA6"; }
static void Cadre(float x, float y, float l, float h, unsigned c, float a = 1) { Rect(x - 3, y, l + 6, h, C(0x0f0b14, a)); Rect(x, y - 3, l, h + 6, C(0x0f0b14, a)); Rect(x, y, l, h, C(c, a)); }
static unsigned Teinte(unsigned c, float k) { auto q = [&](int s) { return unsigned(std::min(255.f, (c >> s & 255) * k)) << s; }; return q(16) | q(8) | q(0); }
struct Grain { float x, y, vx, vy, vie; unsigned c; }; static std::vector<Grain> g_grains;
static void Eclats(float x, float y, float l, float h, int n = 22) { static const unsigned c[] = {0xf07f2e, 0xffb35c, 0xffe08a, 0xfff6df}; for (int i = 0; i < n; ++i) g_grains.push_back({x + SDL_randf() * l, y + SDL_randf() * h, (SDL_randf() - .5f) * 260, -60 - SDL_randf() * 200, .5f + SDL_randf() * .5f, c[SDL_rand(4)]}); }
static std::map<S, float> g_anim; static float Anim(const S& k, float but, float v = 14) { float& a = g_anim[k]; a += (but - a) * std::min(1.f, g_dt * v); return a; }
static bool Dans(float x, float y, float l, float h) { return E.p.x >= x * u && E.p.y >= y * u && E.p.x < (x + l) * u && E.p.y < (y + h) * u; }
// Bouton : rend vrai s'il est actionne.
static bool Bouton(const S& id, float x, float y, float l, float h, const S& t, bool choisi, float taille = 20, unsigned base = 0x5a5468, bool titre = false, bool actif = true) {
  float a = Anim("b" + id, choisi ? 1.f : 0.f), pouls = choisi ? .5f + .5f * std::sin(float(g_t) * 5) : 0; unsigned c = choisi ? 0xf07f2e : base; float g = a * 4; x -= g, y -= g / 2, l += 2 * g, h += g;
  if (a > .02f) for (int i = 3; i > 0; --i) Rect(x - 3 - i * 3, y - 3 - i * 3, l + 6 + i * 6, h + 6 + i * 6, C(0xffb35c, a * (.05f + .05f * pouls)));
  Cadre(x, y, l, h, c); Rect(x, y, l, 3, C(Teinte(c, 1.35f))); Rect(x, y, 3, h, C(Teinte(c, 1.18f))); Rect(x, y + h - 4, l, 4, C(Teinte(c, .62f))); Rect(x + l - 3, y, 3, h, C(Teinte(c, .74f)));
  if (choisi) { float r = std::fmod(float(g_t) * .55f, 1.6f) * (l + 80) - 60; D->PushClipRect({x * u, y * u}, {(x + l) * u, (y + h) * u}, true); for (int k = 0; k < 6; ++k) Rect(x + r - k * 6, y + k * h / 6, 26, h / 6 + 1, C(0xffffff, .13f)); D->PopClipRect(); }
  ImVec2 m = Taille(t, taille, titre); if (m.x > l - 16) taille *= (l - 16) / m.x, m = Taille(t, taille, titre); Txt(x + l / 2, y + (h - m.y) / 2 - 1, t, taille, C(actif ? choisi ? 0xffffff : 0xf0e9f5 : 0x9a93a5), 1, titre);
  return actif && !false && E.clic && Dans(x, y, l, h); }
static void Glyphe(float& x, float y, int b, const S& t) {  // aide en bas : bouton puis texte
  int f = g_dernier; S e = f ? Etiquette(b, f) : b == 0 ? T("Entr\xC3\xA9" "e", "Enter") : b == 1 ? "\xC3\x89" "chap" : b == 2 ? "X" : b == 3 ? "Y" : b == 11 ? "F5" : Etiquette(b, 1); if (!f && b == 1 && !g_fr) e = "Esc";
  static const unsigned cx[4] = {0x3a9a28, 0xb32222, 0x2456b8, 0xc9a11a}; unsigned c = f == 1 && b < 4 ? cx[b] : 0x4a4558;
  if (f == 2 && b < 4) { float r = 13, X = x + r, Y = y + 13; D->AddCircleFilled({X * u, Y * u}, r * u, C(0x26222e)); ImU32 k = C(b == 0 ? 0x7da7ff : b == 1 ? 0xff7a7a : b == 2 ? 0xf29adf : 0x6fe0b0); float q = 5.5f * u, w = 2.4f * u; ImVec2 o(X * u, Y * u); if (b == 0) D->AddLine({o.x - q, o.y - q}, {o.x + q, o.y + q}, k, w), D->AddLine({o.x - q, o.y + q}, {o.x + q, o.y - q}, k, w); else if (b == 1) D->AddCircle(o, q * 1.1f, k, 0, w); else if (b == 2) D->AddRect({o.x - q, o.y - q}, {o.x + q, o.y + q}, k, 0, 0, w); else D->AddTriangle({o.x, o.y - q * 1.2f}, {o.x - q * 1.2f, o.y + q * .8f}, {o.x + q * 1.2f, o.y + q * .8f}, k, w); x += 2 * r + 7; }
  else { float l = std::max(26.f, Taille(e, 15).x + 14); if (f == 1 && b < 4) D->AddCircleFilled({(x + 13) * u, (y + 13) * u}, 13 * u, C(c)); else Cadre(x + 1, y + 2, l - 2, 22, c); Txt(x + l / 2, y + 5, e, 15, C(0xffffff), 1, false, 0, false); x += l + 7; }
  x += Txt(x, y + 3, t, 18, C(0xe8e0ee)) + 26; }

// ---- decor : paysage de cubes en automne, qui passe du jour a la nuit (petites images agrandies sans flou)
static SDL_Texture *g_decor, *g_decorJour; static int g_dl, g_dh = 180;
static unsigned Alea(unsigned x, unsigned y) { unsigned n = x * 374761393u + y * 668265263u; n = (n ^ n >> 13) * 1274126177u; return n ^ n >> 16; }
static unsigned Melange(unsigned a, unsigned b, float k) { auto q = [&](int s) { float x = float(a >> s & 255), y = float(b >> s & 255); return unsigned(x + (y - x) * k + .5f) << s; }; return q(16) | q(8) | q(0); }
static float Doux(float a, float b, float x) { x = std::clamp((x - a) / (b - a), 0.f, 1.f); return x * x * (3 - 2 * x); }
static SDL_Texture* Paysage(int l, bool jour) {
  std::vector<uint32_t> p(l * g_dh);
  auto M = [&](int x, int y, unsigned c) { if (x >= 0 && y >= 0 && x < l && y < g_dh) p[y * l + x] = 0xff000000 | (c & 255) << 16 | (c & 0xff00) | c >> 16 & 255; };
  auto Mont = [&](int base, int amp, unsigned c, int s) { for (int x = 0; x < l; ++x) { float b = std::floor(x / 10.f); int h = base + int((std::sin(b * .45f + s) + std::sin(b * .19f + s * 2)) * amp / 2 / 5) * 5; for (int y = g_dh - h; y < g_dh; ++y) M(x, y, Teinte(c, .92f + (Alea(x / 5, y / 5 + s) % 4) * .05f)); } };
  Mont(88, 26, jour ? 0x7f9fc4 : 0x33234a, 1); Mont(64, 20, jour ? 0x5f7f86 : 0x2a1d3d, 5);
  const unsigned tronc = jour ? 0x7a5238 : 0x4a2f24, f1 = jour ? 0xe2702a : 0xc75a1e, f2 = jour ? 0xf7ab45 : 0xe88a2e, roche = jour ? 0x8d8c98 : 0x565563, terre = jour ? 0x94634a : 0x65402e, herbe = jour ? 0xf08a34 : 0xdf6b26;
  for (int q = 0; q * 10 < l; ++q) { int h = 3 + int(1.6f * (std::sin(q * .5f) + std::sin(q * .23f + 2))); h = std::clamp(h, 1, 6); if (q % 9 == 4) { int X = q * 10 + 2, Y = g_dh - h * 10; for (int y = 0; y < 22; ++y) for (int x = 0; x < 6; ++x) M(X + x, Y - y, Teinte(tronc, .85f + (Alea(x, y / 2 + q) % 4) * .1f)); for (int y = 0; y < 22; ++y) for (int x = -9; x < 15; ++x) if (!((x < -5 || x > 10) && (y < 4 || y > 17)) && Alea(x + q * 40, y) % 9) M(X + x, Y - 40 + y, Teinte(Alea((x + 50) / 3, y / 3 + q) % 3 ? f1 : f2, .75f + (Alea(x + 90, y + q) % 5) * .08f)); }
    for (int r = 0; r < h; ++r) for (int y = 0; y < 10; ++y) for (int x = 0; x < 10; ++x) { unsigned a = Alea(q * 10 + x, r * 10 + y + 900), c = r < h - 3 ? roche : terre; if (r == h - 1 && y < 3 + int(Alea(q * 10 + x, 5) & 1)) c = herbe; M(q * 10 + x, g_dh - (r + 1) * 10 + y, Teinte(c, .74f + (a % 5) * .08f)); } }
  SDL_Texture* t = SDL_CreateTexture(g_r, SDL_PIXELFORMAT_ABGR8888, SDL_TEXTUREACCESS_STATIC, l, g_dh); SDL_SetTextureScaleMode(t, SDL_SCALEMODE_NEAREST); SDL_SetTextureBlendMode(t, SDL_BLENDMODE_BLEND); SDL_UpdateTexture(t, 0, p.data(), l * 4); return t; }
static void Decor() { int l = std::max(320, int(std::ceil(W / 4))); if (g_decor && l == g_dl) return; if (g_decor) SDL_DestroyTexture(g_decor), SDL_DestroyTexture(g_decorJour); g_dl = l; g_decor = Paysage(l, false); g_decorJour = Paysage(l, true); }
// L'heure du decor, de 0 a 24. Le cycle part de la vraie heure et fait un tour en quatre minutes.
static float HeureDecor() {
  static const char* essai = getenv("FOX_HEURE"); if (essai) return float(atof(essai));
  const S m = I("decor", "cycle"); if (m == "nuit") return 0; if (m == "jour") return 12;
  time_t t = time(0); tm v = *localtime(&t); float h = v.tm_hour + v.tm_min / 60.f + v.tm_sec / 3600.f; if (m == "heure") return h;
  static float depart = h; return std::fmod(depart + float(g_t) * .1f, 24.f); }
static void DessinDecor() {
  Decor(); struct Cle { float h; unsigned haut, bas; };
  static const Cle k[] = {{0, 0x101533, 0x5a2e55}, {5, 0x101533, 0x5a2e55}, {6.2f, 0x3b437f, 0xf0925f}, {7.5f, 0x5a9ad8, 0xffd9a8}, {9, 0x4b97e0, 0xbfe0f4}, {15.5f, 0x4b97e0, 0xc6e3f2}, {17.5f, 0x5a86c8, 0xffd08a}, {19, 0x4a3478, 0xf26a35}, {20.2f, 0x1f1c4a, 0x8a3a58}, {21.5f, 0x101533, 0x5a2e55}, {24, 0x101533, 0x5a2e55}};
  const float h = HeureDecor(); int i = 0; while (i < 9 && h >= k[i + 1].h) ++i; const float f = (h - k[i].h) / (k[i + 1].h - k[i].h); const unsigned ch = Melange(k[i].haut, k[i + 1].haut, f), cb = Melange(k[i].bas, k[i + 1].bas, f);
  const float jour = Doux(5.6f, 8, h) * (1 - Doux(17.8f, 20.6f, h)), nuit = 1 - Doux(4.8f, 6.6f, h) * (1 - Doux(18.8f, 21, h));
  for (int y = 0; y < 30; ++y) Rect(0, y * 24.f, W, 25, C(Melange(ch, cb, y / 29.f)));
  if (nuit > .01f) for (int i = 0; i < 90; ++i) { unsigned a = Alea(i, 7); float x = float(a % 1000) / 1000 * W, y = float((a >> 10) % 360), s = .35f + .35f * std::sin(float(g_t) * (.6f + (a >> 20) % 10 * .15f) + i); Rect(x, y, 3, 3, C(0xfff3d6, s * nuit)); }
  // Le soleil, puis la lune : carres, ils montent d'un cote et descendent de l'autre.
  auto Astre = [&](float lever, float duree, bool soleil) { float q = std::fmod(h - lever + 24, 24.f) / duree; if (q >= 1) return; float x = W * (.04f + .92f * q) - 52, y = 440 - 428 * std::pow(std::sin(q * 3.14159f), .6f);
    x = std::floor(x), y = std::floor(y); if (soleil) for (int n = 3; n > 0; --n) Rect(x - n * 14, y - n * 14, 104 + n * 28, 104 + n * 28, C(0xfff0b0, .10f));
    for (int j = 0; j < 7; ++j) for (int i = 0; i < 7; ++i) { if (!soleil && (i == 0 || i == 6) && (j == 0 || j == 6)) continue; const bool bord = !i || !j || i == 6 || j == 6; const unsigned c = soleil ? bord ? 0xffd75e : 0xfff6c8 : 0xffe9b8; Rect(x + i * 15, y + j * 15, 15.5f, 15.5f, C(Teinte(c, soleil ? 1.f : .86f + (Alea(i, j + 3) % 4) * .05f))); } };
  Astre(5.6f, 13.8f, true); Astre(19.2f, 10.8f, false);
  // Nuages en blocs
  const unsigned cn = Melange(Melange(0x3a3560, 0xffffff, jour), cb, (1 - jour) * .35f); const float an = .16f + .6f * jour;
  for (int i = 0; i < 7; ++i) { unsigned a = Alea(i, 41); float x = std::fmod(float(a % 2400) + float(g_t) * (5 + a % 4), W + 460) - 420, y = std::floor(30 + float((a >> 12) % 230)); x = std::floor(x / 2) * 2; const int n = 4 + (a >> 8) % 4; for (int j = 0; j < n; ++j) { const unsigned b = Alea(i * 16 + j, 9); const float hh = 18 + 18 * (b % 2); Rect(x + j * 42, y + 36 - hh, 42, hh + (b >> 3) % 2 * 18, C(cn, an)); } }
  const float chaud = std::max(0.f, 1 - std::fabs(h - 6.6f) / 1.5f) + std::max(0.f, 1 - std::fabs(h - 18.7f) / 1.7f); const unsigned teinte = Melange(0xffffff, 0xffb48c, std::min(1.f, chaud) * .6f); const ImVec2 q(g_dl * 4 * u, 720 * u);
  D->AddImage((ImTextureID)g_decor, {0, 0}, q, {0, 0}, {1, 1}, C(teinte)); if (jour > .003f) D->AddImage((ImTextureID)g_decorJour, {0, 0}, q, {0, 0}, {1, 1}, C(teinte, jour));
  for (int i = 0; i < 26; ++i) { unsigned a = Alea(i, 77); float v = 16 + a % 22, y = std::fmod((a >> 8) % 720 + float(g_t) * v, 760.f) - 20, x = std::fmod((a >> 4) % 2000 + float(g_t) * (12 + a % 9) + std::sin(float(g_t) * .9f + i) * 26, W + 40) - 20; Rect(x, y, 5, 5, C(a & 64 ? 0xe8742c : 0xc2521c, .75f)); }
  // Voile en haut : le titre et le profil restent lisibles en plein jour.
  if (float v = 1 - nuit; v > .01f) D->AddRectFilledMultiColor({0, 0}, {W * u, 190 * u}, C(0x0d0a18, .72f * v), C(0x0d0a18, .72f * v), C(0x0d0a18, 0), C(0x0d0a18, 0)); }
static const char* kRenard[] = {"o..........o", "oo........oo", "owo......owo", "owwooooooowo", "oooooooooooo", "oooooooooooo", "okwoooooowko", "okkooooookko", "owwoooooowwo", ".wwwokkowww.", "..wwwkkwww..", "....wwww...."};
static void Renard(float x, float y, float p) { bool cligne = std::fmod(g_t, 4.3) < .13; for (int j = 0; j < 12; ++j) for (int i = 0; i < 12; ++i) { char c = kRenard[j][i]; if (c == '.') continue; if (cligne && (j == 6 || j == 7) && (i < 4 || i > 7)) c = j == 7 && (i == 1 || i == 2 || i == 9 || i == 10) ? 'k' : 'o'; unsigned k = c == 'o' ? 0xf07f2e : c == 'w' ? 0xfff1df : 0x241a24; if (c == 'o') k = Teinte(k, .92f + (Alea(i, j) % 4) * .05f); Rect(x + i * p, y + j * p, p + .5f, p + .5f, C(k)); } }

// ---------------------------------------------------------------- profils
struct Profil { S id; Ini i; SDL_Texture* photo = nullptr; int mondes = 0, succes = 0; double taille = 0; S nom() const { return i("nom", "Joueur"); } fs::path dossier() const { return P(g_dos) / "profils" / id; } fs::path sauvegardes() const { S s = i("sauvegardes"); return s.empty() ? dossier() / "sauvegardes" : P(g_dos) / P(s); } };
static std::vector<Profil> g_prof; static int g_actif = 0;
static SDL_Texture* Image(const fs::path& p) { auto o = LireOctets(p); int l, h, n; if (o.empty()) return 0; uint8_t* d = stbi_load_from_memory(o.data(), int(o.size()), &l, &h, &n, 4); if (!d) return 0; SDL_Texture* t = SDL_CreateTexture(g_r, SDL_PIXELFORMAT_ABGR8888, SDL_TEXTUREACCESS_STATIC, l, h); SDL_UpdateTexture(t, 0, d, l * 4); SDL_SetTextureBlendMode(t, SDL_BLENDMODE_BLEND); stbi_image_free(d); return t; }
// Les succes obtenus : numero -> date. L'ancienne et la derniere version du jeu ont chacune leur dossier.
static std::map<int, long long> DatesSucces(const Profil& p) { std::map<int, long long> r; for (const char* q : {"", " TU75"}) { std::ifstream s(P(U(p.sauvegardes()) + q) / "achievements" / "584111F7.toml"); S l; int id = 0; while (std::getline(s, l)) { l = Net(l); if (!l.compare(0, 10, "[unlocked.")) r[id = atoi(l.c_str() + 10)] = 0; else if (id && !l.compare(0, 8, "filetime")) { long long v = atoll(l.c_str() + l.find('=') + 1); if (!r[id] || v < r[id]) r[id] = v; } } } return r; }
static void Compter(Profil& p) { p.mondes = p.succes = 0; p.taille = 0; for (const char* v : {"", " TU75"}) { int m = 0; double t = 0; std::error_code e; for (auto it = fs::recursive_directory_iterator(P(U(p.sauvegardes()) + v), e); !e && it != fs::recursive_directory_iterator(); it.increment(e)) { std::error_code f; if (it->is_directory(f)) { S n = U(it->path().filename()), a = U(it->path().parent_path().filename()); if (a == "00000001" && !n.compare(0, 4, "Save") && U(it->path().parent_path().parent_path().filename()) != "Headers") ++m; } else t += double(it->file_size(f)); } if (m > p.mondes) p.mondes = m; if (t > p.taille) p.taille = t; } p.succes = int(DatesSucces(p).size()); }
static Profil Nouveau(const S& nom, const S& sauv = "") { Profil p; int n = 1; while (Existe(P(g_dos) / "profils" / std::to_string(n))) ++n; p.id = std::to_string(n); p.i.p = p.dossier() / "profil.ini"; p.i.v["nom"] = nom; p.i.v["couleur"] = std::to_string(n % 6); if (!sauv.empty()) p.i.v["sauvegardes"] = sauv; p.i.Ecrire(); return p; }
static void Profils() { for (auto& p : g_prof) if (p.photo) SDL_DestroyTexture(p.photo); g_prof.clear(); std::error_code e; for (auto& d : fs::directory_iterator(P(g_dos) / "profils", e)) { if (!Existe(d.path() / "profil.ini")) continue; Profil p; p.id = U(d.path().filename()); p.i.Lire(d.path() / "profil.ini"); p.photo = Image(d.path() / "photo.png"); g_prof.push_back(p); }
  std::sort(g_prof.begin(), g_prof.end(), [](auto& a, auto& b) { return atoi(a.id.c_str()) < atoi(b.id.c_str()); }); if (g_prof.empty()) g_prof.push_back(Nouveau(T("Joueur 1", "Player 1"), "sauvegardes")); g_actif = 0; S a = I("profil"); for (size_t i = 0; i < g_prof.size(); ++i) if (g_prof[i].id == a) g_actif = int(i); for (auto& p : g_prof) Compter(p); }
static const unsigned kCoul[6] = {0xf07f2e, 0x4a90d9, 0x5aa84a, 0xb05ad0, 0xd94a5a, 0x3fb0a5};
static void Avatar(const Profil& p, float x, float y, float t) { D->AddCircleFilled({(x + t / 2) * u, (y + t / 2) * u}, (t / 2 + 4) * u, C(0x0f0b14), 48); if (p.photo) D->AddImageRounded((ImTextureID)p.photo, {x * u, y * u}, {(x + t) * u, (y + t) * u}, {0, 0}, {1, 1}, IM_COL32_WHITE, t * u / 2); else { D->AddCircleFilled({(x + t / 2) * u, (y + t / 2) * u}, t / 2 * u, C(kCoul[p.i.N("couleur", 0) % 6]), 48); Renard(x + t * .2f, y + t * .22f, t * .05f); } }

#include "fenetres.h"
#include "pages.h"
#include "boucle.h"
