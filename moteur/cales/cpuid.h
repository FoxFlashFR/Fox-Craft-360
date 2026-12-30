// le compilateur et mingw declarent tous deux __cpuidex
#pragma once
#define __cpuidex __cpuidex_clang
#include_next <cpuid.h>
#undef __cpuidex
