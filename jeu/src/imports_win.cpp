// Raccords vers les fonctions systeme du moteur (rexruntime) : son editeur de liens n'exporte pas les noms en __imp_, on les retrouve par son registre.
#include <windows.h>
#include <cstdio>
#include <cstdlib>
#include <unordered_map>
#include <string>
#include <utility>
#include <vector>
extern "C" { extern void* rex_ptr[]; extern const char* const rex_noms[]; extern const int rex_nb; }
static void Absente() { std::fputs("fonction systeme absente\n", stderr); std::abort(); }
__attribute__((constructor(101))) static void Raccorder() {
  HMODULE m = GetModuleHandleW(L"librexruntime.dll"); using R = std::vector<std::pair<const char*, void*>>; auto r = m ? (R*)(void*)GetProcAddress(m, "_ZZN3rex3ppc18GetPPCFuncRegistryEvE8registry") : nullptr;
  std::unordered_map<std::string, void*> t; if (r) for (auto& [n, p] : *r) t.emplace(n, p);
  int manque = 0; for (int i = 0; i < rex_nb; ++i) { auto j = t.find(rex_noms[i]); rex_ptr[i] = j != t.end() ? j->second : (++manque, (void*)&Absente); if (j == t.end()) std::fprintf(stderr, "absente : %s\n", rex_noms[i]); }
  if (manque) std::fprintf(stderr, "%d fonctions absentes sur %d\n", manque, rex_nb);
}
