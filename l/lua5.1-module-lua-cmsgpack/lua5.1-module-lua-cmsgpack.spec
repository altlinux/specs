%{?optflags_lto:%global optflags_lto %optflags_lto -ffat-lto-objects}

Name: lua5.1-module-lua-cmsgpack
Version: 0.4.0
Release: alt1
Summary: MessagePack implementation for Lua 5.1 and LuaJIT

License: MIT
Group: Development/Other
Url: https://github.com/antirez/lua-cmsgpack
# Source-url: https://github.com/antirez/lua-cmsgpack/archive/refs/tags/%version.tar.gz
Source: %name-%version.tar
Source1: lua_cmsgpack.h
Source2: lua5.1-cmsgpack.pc

BuildRequires: liblua5.1-devel lua5.1 gcc pkg-config

%description
Self-contained MessagePack serialization module for Lua 5.1 and LuaJIT.

%package -n liblua5.1-cmsgpack-devel
Summary: Static MessagePack library and header for embedding Lua 5.1
Group: Development/C

%description -n liblua5.1-cmsgpack-devel
Position-independent static library exporting luaopen_cmsgpack, a C/C++
header and pkg-config metadata. Link with the application's chosen
Lua 5.1 compatible runtime, including LuaJIT.

%prep
%setup

%build
# Keep Lua symbols unresolved so the host selects Lua 5.1 or LuaJIT.
gcc %optflags -fPIC $(pkg-config --cflags lua5.1) -c lua_cmsgpack.c -o lua_cmsgpack.o
gcc %optflags -shared -o cmsgpack.so lua_cmsgpack.o -lm
ar rcs liblua5.1-cmsgpack.a lua_cmsgpack.o

%install
install -Dm755 cmsgpack.so %buildroot%_libdir/lua/5.1/cmsgpack.so
mkdir -p %buildroot%_libdir/lua/5.1/cmsgpack
ln -s ../cmsgpack.so %buildroot%_libdir/lua/5.1/cmsgpack/safe.so
install -Dm644 liblua5.1-cmsgpack.a %buildroot%_libdir/liblua5.1-cmsgpack.a
install -Dm644 %SOURCE1 %buildroot%_includedir/lua5.1-cmsgpack/lua_cmsgpack.h
install -Dm644 %SOURCE2 %buildroot%_pkgconfigdir/lua5.1-cmsgpack.pc
subst 's|@LIBDIR@|%_libdir|g; s|@VERSION@|%version|g' %buildroot%_pkgconfigdir/lua5.1-cmsgpack.pc

%check
mkdir -p cmsgpack
ln -s ../cmsgpack.so cmsgpack/safe.so
LUA_CPATH='./?.so;;' lua5.1 test.lua

%files
%doc README.md lua_cmsgpack.c
%_libdir/lua/5.1/cmsgpack.so
%_libdir/lua/5.1/cmsgpack/

%files -n liblua5.1-cmsgpack-devel
%_includedir/lua5.1-cmsgpack/
%_libdir/liblua5.1-cmsgpack.a
%_pkgconfigdir/lua5.1-cmsgpack.pc

%changelog
* Sun Dec 20 2026 Vitaly Lipatov <lav@altlinux.ru> 0.4.0-alt1
- initial build for Sisyphus.

