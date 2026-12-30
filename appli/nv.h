// Generation d'images de la carte NVIDIA (Smooth Motion, serie RTX 40 et 50) : le reglage officiel du pilote, pour ce jeu seulement.
#pragma once
#include <cstdint>
#include <cstdlib>
#include <cstring>
#include <cwchar>
namespace nv {
typedef void* H; typedef uint32_t u;
struct Chaine { wchar_t s[2048]; };
struct Profil { u version; Chaine nom; u gpu, predefini, apps, reglages; };
struct App { u version, predefini; Chaine nom, titre, lanceur, dossier; u bits; Chaine ligne; };
struct Reglage { u version; Chaine nom; u id, type, lieu, courantPre, preValide; union { u v; BYTE b[4100]; } pre; union { u v; BYTE b[4100]; } cour; };
static_assert(sizeof(Profil) == 4116 && sizeof(App) == 20492 && sizeof(Reglage) == 12320, "tailles NVAPI");
static void* (*Q)(u);
static const u kSM = 0xB0D384C0, kAPI = 0xB0CC0875;
static const wchar_t* kNom = L"Fox Craft 360";
// mode 0 lire, 1 activer, 2 couper ; etat rendu dans *etat ; retour 0 = ok, sinon code NVAPI (-9999 : pas de pilote, -9998 : trop ancien)
static int Aller(const wchar_t* exe, int mode, int* etat) {
  *etat = 0;
  if (!Q) { HMODULE m = LoadLibraryW(L"nvapi64.dll"); if (m) Q = (void* (*)(u))(void*)GetProcAddress(m, "nvapi_QueryInterface"); }
  if (!Q) return -9999;
  auto ini = (int (*)())Q(0x0150E828);
  auto ver = (int (*)(u*, char*))Q(0x2926AAAD);
  auto cs = (int (*)(H*))Q(0x0694D52E); auto ds = (int (*)(H))Q(0xDAD9CFF8);
  auto ls = (int (*)(H))Q(0x375DBD6B); auto ss = (int (*)(H))Q(0xFCBC7E14);
  auto fa = (int (*)(H, const wchar_t*, H*, App*))Q(0xEEE566B2);
  auto fp = (int (*)(H, const wchar_t*, H*))Q(0x7E4A9A0B);
  auto cp = (int (*)(H, Profil*, H*))Q(0xCC176068); auto ca = (int (*)(H, H, App*))Q(0x4347A9DE);
  void* s1 = Q(0x8A2CF5F5); if (!s1) s1 = Q(0x577DD202); auto st = (int (*)(H, H, Reglage*, u, u))s1;
  void* g1 = Q(0xEA99498D); if (!g1) g1 = Q(0x73BF8338); auto gt = (int (*)(H, H, u, Reglage*, u*))g1;
  if (!ini || !cs || !ds || !ls || !ss || !fa || !fp || !cp || !ca || !st || !gt) return -9998;
  int r = ini(); if (r) return r;
  u v = 0; char br[64] = {}; if (ver && !ver(&v, br) && v < 57186) return -9998;
  H s = 0; if ((r = cs(&s))) return r;
  static Chaine nomExe; memset(&nomExe, 0, sizeof nomExe); wcsncpy(nomExe.s, exe, 2047);
  static Chaine nomPro; memset(&nomPro, 0, sizeof nomPro); wcscpy(nomPro.s, kNom);
  App* a = (App*)calloc(1, sizeof(App)); Reglage* g = (Reglage*)calloc(1, sizeof(Reglage)); Profil* q = (Profil*)calloc(1, sizeof(Profil));
  a->version = sizeof(App) | 4 << 16; g->version = sizeof(Reglage) | 1 << 16; q->version = sizeof(Profil) | 1 << 16;
  H p = 0;
  do {
    if ((r = ls(s))) break;
    r = fa(s, nomExe.s, &p, a);
    if (r == -166) {
      if (mode != 1) { r = 0; break; }
      r = fp(s, nomPro.s, &p);
      if (r == -163) { q->nom = nomPro; r = cp(s, q, &p); }
      if (r) break;
      memset(a, 0, sizeof *a); a->version = sizeof(App) | 4 << 16; a->nom = nomExe; a->titre = nomPro;
      if ((r = ca(s, p, a))) break;
    } else if (r) break;
    if (mode) {
      g->id = kSM; g->cour.v = mode == 1; if ((r = st(s, p, g, 0, 0))) break;
      if (mode == 1) { g->id = kAPI; g->cour.v = 7; if ((r = st(s, p, g, 0, 0))) break; }
      if ((r = ss(s))) break;
    }
    memset(g, 0, sizeof *g); g->version = sizeof(Reglage) | 1 << 16; u x = 0;
    r = gt(s, p, kSM, g, &x); if (r == -160) r = 0; else if (!r) *etat = g->cour.v == 1;
  } while (0);
  free(a); free(g); free(q); ds(s); return r;
}
// Les deux moteurs (TU9 et TU75) recoivent le meme reglage.
static int Images(int mode, int* etat) {
  int e = 0, r = 0; *etat = 1;
  for (auto x : {L"Minecraft Xbox 360.exe", L"Minecraft Xbox 360 TU75.exe"}) { int n = Aller(x, mode, &e); if (n && !r) r = n; if (!e) *etat = 0; }
  return r;
}
// Avec les droits administrateur si Windows les demande.
static int Regler(bool oui) {
  int e = 0, r = Images(oui ? 1 : 2, &e); if (!r && e == int(oui)) return 0; if (r == -9999 || r == -9998) return r;
  wchar_t p[MAX_PATH]; GetModuleFileNameW(0, p, MAX_PATH); SHELLEXECUTEINFOW x = {sizeof x}; x.fMask = SEE_MASK_NOCLOSEPROCESS; x.lpVerb = L"runas"; x.lpFile = p; x.lpParameters = oui ? L"/images 1" : L"/images 2"; x.nShow = SW_HIDE;
  if (!ShellExecuteExW(&x)) return -1223; if (x.hProcess) WaitForSingleObject(x.hProcess, 20000), CloseHandle(x.hProcess);
  r = Images(0, &e); return r ? r : e == int(oui) ? 0 : -1;
}
}  // namespace nv
