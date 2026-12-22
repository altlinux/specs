%define _unpackaged_files_terminate_build 1
%define toolroot %_libdir/%name
%define llvm_bindir %_prefix/lib/llvm-23.1/bin

Name: emscripten
Version: 7.0.4
Release: alt1

Summary: C and C++ toolchain for WebAssembly
Group: Development/C++
License: (MIT OR NCSA) AND Apache-2.0 WITH LLVM-exception AND Apache-2.0 AND MPL-2.0 AND BSD-2-Clause AND BSD-3-Clause AND Zlib AND LGPL-2.1-or-later
URL: https://emscripten.org/
VCS: https://github.com/emscripten-core/emscripten.git

Source0: %name-%version.tar
Source1: %name-%version-js-sources.tar
Patch0: 0001-emscripten-clang-memory-builtins.patch
Patch1: 0002-emscripten-clang-rodata.patch
Patch2: 0003-emscripten-clang-personality.patch

ExclusiveArch: x86_64 aarch64
# Python entry points use private modules. Sysroot headers target Wasm.
AutoReqProv: yes,nopython,nopython3,nocpp
BuildRequires: clang23.1
BuildRequires: clang23.1-support
BuildRequires: llvm23.1
BuildRequires: lld23.1
BuildRequires: binaryen
BuildRequires: esbuild
BuildRequires: node
BuildRequires: python3
BuildRequires: python3-module-packaging

Requires: clang23.1
Requires: clang23.1-support
Requires: llvm23.1
Requires: lld23.1
Requires: binaryen >= 134
Requires: node
Requires: python3
Requires: python3-module-packaging

%description
Emscripten uses Clang, LLVM and Binaryen to compile C and C++ to WebAssembly.
It provides compiler drivers, JavaScript runtime and linker tools, a CMake
toolchain, system library sources and port recipes.

%prep
%setup -q -a 1
%autopatch -p1
mv %name-%version-js-sources node_modules
echo '%version' > emscripten-version.txt

%build
python3 tools/maint/create_entry_points.py
esbuild tools/compiler.mjs tools/preprocessor.mjs tools/acorn-optimizer.mjs \
    tools/unsafe_optimizations.mjs tools/lz4-compress.mjs \
    --alias:acorn=./node_modules/acorn/src/index.js \
    --platform=node --format=esm --bundle --splitting \
    --out-extension:.js=.mjs --outdir=dist

%install
install -d %buildroot%toolroot %buildroot%_bindir
cp -a dist src system media cmake emscripten-version.txt %buildroot%toolroot/
install -d %buildroot%toolroot/tools %buildroot%toolroot/third_party
find tools -mindepth 1 -maxdepth 1 ! -name maint ! -name pylauncher \
    -exec cp -a -t %buildroot%toolroot/tools/ -- {} +
cp -a third_party/. %buildroot%toolroot/third_party/
rm -rf %buildroot%toolroot/third_party/ply/{doc,example,test,setup.py}
for command in em++ em-config emar embuilder emcc emcmake emconfigure emdwp \
               emmake emnm empath-split emprofile emranlib emrun emscan-deps \
               emsize emstrip emsymbolizer; do
    install -pm755 "$command" %buildroot%toolroot/
    if [ -f "$command.py" ]; then
        install -pm755 "$command.py" %buildroot%toolroot/
    fi
    cat > %buildroot%_bindir/"$command" <<SH
#!/bin/sh
exec %toolroot/$command "\$@"
SH
    chmod 755 %buildroot%_bindir/"$command"
done
cat > %buildroot%toolroot/.emscripten <<'PY'
import os
LLVM_ROOT = '%llvm_bindir'
BINARYEN_ROOT = '%_prefix'
NODE_JS = '%_bindir/node'
CACHE = os.path.join(os.environ.get('XDG_CACHE_HOME') or
                     os.path.expanduser('~/.cache'), 'emscripten', '%EVR')
PY
find %buildroot%toolroot -type d -name __pycache__ -prune -exec rm -rf {} +
mkdir -p compiler-licenses
find node_modules -type f \( -iname 'license*' -o -iname 'copying*' \) \
    -exec cp --parents -t compiler-licenses -- {} +

%check
export EM_CONFIG="%buildroot%toolroot/.emscripten"
export EM_CACHE="$PWD/check-cache"
export EMCC_CORES=4
export PYTHONDONTWRITEBYTECODE=1
compiler=%buildroot%toolroot
"$compiler/emcc" -O0 -sENVIRONMENT=node test/hello_world.c -o hello.js
node hello.js | grep -Fx 'Hello, world!'
"$compiler/em++" -O2 -fwasm-exceptions -sENVIRONMENT=node \
    test/core/test_exceptions_2.cpp -o exceptions.js
test "$(node exceptions.js)" = "$(cat test/core/test_exceptions_2.out)"
"$compiler/emcc" -O2 -sENVIRONMENT=node test/core/test_memmove.c -o memmove.js
test "$(node memmove.js)" = "$(cat test/core/test_memmove.out)"

%files
%doc LICENSE AUTHORS ChangeLog.md
%doc compiler-licenses
%_bindir/em++
%_bindir/em-config
%_bindir/emar
%_bindir/embuilder
%_bindir/emcc
%_bindir/emcmake
%_bindir/emconfigure
%_bindir/emdwp
%_bindir/emmake
%_bindir/emnm
%_bindir/empath-split
%_bindir/emprofile
%_bindir/emranlib
%_bindir/emrun
%_bindir/emscan-deps
%_bindir/emsize
%_bindir/emstrip
%_bindir/emsymbolizer
%toolroot/

%changelog
* Thu Dec 10 2026 Ivan Khanas <xeno@altlinux.org> 7.0.4-alt1
- Initial build for ALT.
