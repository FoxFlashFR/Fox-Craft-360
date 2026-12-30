// Outils : fichiers, reglages, langue. Fox Craft 360, FoxFlashFR.
#pragma once
#include <SDL3/SDL.h>
#include <algorithm>
#include <cstdio>
#include <cstring>
#include <ctime>
#include <filesystem>
#include <fstream>
#include <functional>
#include <map>
#include <sstream>
#include <string>
#include <vector>
#include <chrono>
namespace fs = std::filesystem;
typedef std::string S;
inline fs::path P(const S& s) { return fs::u8path(s); }
inline S U(const fs::path& p) { auto s = p.u8string(); return S(s.begin(), s.end()); }
inline std::vector<uint8_t> LireOctets(const fs::path& p) {
  std::ifstream f(p, std::ios::binary);
  return std::vector<uint8_t>((std::istreambuf_iterator<char>(f)), {});
}
inline bool Existe(const fs::path& p) { std::error_code e; return fs::exists(p, e); }
inline S Net(S s) { while (!s.empty() && strchr(" \t\r\n", s.back())) s.pop_back(); size_t i = 0; while (i < s.size() && strchr(" \t", s[i])) ++i; return s.substr(i); }

// cle=valeur
struct Ini {
  fs::path p; std::map<S, S> v;
  void Lire(const fs::path& q) { p = q; v.clear(); std::ifstream f(q); S l; while (std::getline(f, l)) { size_t i = l.find('='); if (i != S::npos) v[Net(l.substr(0, i))] = Net(l.substr(i + 1)); } }
  void Ecrire() const { std::error_code e; fs::create_directories(p.parent_path(), e); fs::path t = p; t += ".tmp"; { std::ofstream f(t, std::ios::binary); for (auto& [a, b] : v) f << a << '=' << b << '\n'; } fs::rename(t, p, e); }
  S operator()(const S& c, const S& d = "") const { auto i = v.find(c); return i == v.end() ? d : i->second; }
  int N(const S& c, int d) const { auto i = v.find(c); return i == v.end() || i->second.empty() ? d : atoi(i->second.c_str()); }
  double F(const S& c, double d) const { auto i = v.find(c); return i == v.end() || i->second.empty() ? d : atof(i->second.c_str()); }
  void M(const S& c, const S& x) { v[c] = x; Ecrire(); }
  void M(const S& c, int x) { M(c, std::to_string(x)); }
};
// Fichier de reglages du jeu (touches) : on ne change que la ligne voulue.
struct Toml {
  fs::path p;
  S Lire(const S& c, const S& d) const { std::ifstream f(p); S l; while (std::getline(f, l)) { S t = Net(l); if (t.compare(0, c.size(), c) || t.size() <= c.size() || (t[c.size()] != ' ' && t[c.size()] != '=')) continue; size_t i = t.find('='); if (i == S::npos) continue; t = Net(t.substr(i + 1)); if (t.size() > 1 && (t[0] == '"' || t[0] == '\'')) t = t.substr(1, t.size() - 2); return t; } return d; }
  void Ecrire(const S& c, const S& x, bool texte) const {
    std::vector<S> L; { std::ifstream f(p); S l; while (std::getline(f, l)) { while (!l.empty() && l.back() == '\r') l.pop_back(); L.push_back(l); } }
    S n = c + " = " + (texte ? "\"" + x + "\"" : x); bool fait = false; size_t sect = L.size();
    for (size_t i = 0; i < L.size(); ++i) { S t = Net(L[i]); if (!t.empty() && t[0] == '[' && sect == L.size()) sect = i; if (!t.compare(0, c.size(), c) && t.size() > c.size() && (t[c.size()] == ' ' || t[c.size()] == '=')) { if (x == "\x01") L[i].clear(); else L[i] = n; fait = true; } }
    if (!fait && x != "\x01") L.insert(L.begin() + sect, n);
    std::ofstream f(p, std::ios::binary); for (auto& l : L) f << l << '\n';
  }
  void Oter(const S& c) const { Ecrire(c, "\x01", true); }
};
inline bool g_fr = true;
inline const char* T(const char* f, const char* e) { return g_fr ? f : e; }
inline S Go(double o) { char b[40]; if (o >= 1e9) snprintf(b, 40, "%.1f %s", o / 1e9, T("Go", "GB")); else snprintf(b, 40, "%.0f %s", o / 1e6, T("Mo", "MB")); if (g_fr) for (char* c = b; *c; ++c) if (*c == '.') *c = ','; return b; }
inline S Duree(int s) { char b[60]; if (s < 60) snprintf(b, 60, "%d s", s); else if (s < 3600) snprintf(b, 60, "%d min", s / 60); else snprintf(b, 60, "%d h %02d", s / 3600, s / 60 % 60); return b; }
inline std::vector<uint32_t> Lettres(const S& s) { std::vector<uint32_t> r; for (size_t i = 0; i < s.size();) { unsigned char c = s[i]; int n = c < 0x80 ? 1 : c < 0xe0 ? 2 : c < 0xf0 ? 3 : 4; uint32_t x = c < 0x80 ? c : c & (0xff >> (n + 1)); for (int k = 1; k < n && i + k < s.size(); ++k) x = x << 6 | (s[i + k] & 63); r.push_back(x); i += n; } return r; }
inline void OterLettre(S& s) { while (!s.empty() && (s.back() & 0xc0) == 0x80) s.pop_back(); if (!s.empty()) s.pop_back(); }
