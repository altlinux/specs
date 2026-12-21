%{?optflags_lto:%global optflags_lto %optflags_lto -ffat-lto-objects}

Name: lua5.1-module-lua-cjson
Version: 2.1.0.20
Release: alt1
Summary: Fast JSON encoding and parsing for Lua 5.1 and LuaJIT

License: MIT
Group: Development/Other
Url: https://github.com/openresty/lua-cjson
# Source-url: https://github.com/openresty/lua-cjson/archive/refs/tags/%version.tar.gz
Source: %name-%version.tar
Source1: lua_cjson.h
Source2: lua5.1-cjson.pc

BuildRequires: liblua5.1-devel lua5.1 gcc pkg-config

%description
Lua CJSON provides fast JSON encoding and parsing for Lua 5.1 and LuaJIT.

%package -n liblua5.1-cjson-devel
Summary: Static Lua CJSON library and header for embedding
Group: Development/C

%description -n liblua5.1-cjson-devel
Static position-independent library exporting luaopen_cjson and
luaopen_cjson_safe, a C/C++ header, and pkg-config metadata. Link the
application with its chosen Lua 5.1 compatible runtime (Lua or LuaJIT).

%prep
%setup

%build
%make_build CFLAGS="%optflags" LUA_INCLUDE_DIR="$(pkg-config --variable=includedir lua5.1)"
ar rcs liblua5.1-cjson.a lua_cjson.o strbuf.o fpconv.o

%install
install -Dm755 cjson.so %buildroot%_libdir/lua/5.1/cjson.so
mkdir -p %buildroot%_libdir/lua/5.1/cjson
ln -s ../cjson.so %buildroot%_libdir/lua/5.1/cjson/safe.so
install -Dm644 lua/cjson/util.lua %buildroot%_datadir/lua/5.1/cjson/util.lua
install -Dm644 liblua5.1-cjson.a %buildroot%_libdir/liblua5.1-cjson.a
install -Dm644 %SOURCE1 %buildroot%_includedir/lua5.1-cjson/lua_cjson.h
install -Dm644 %SOURCE2 %buildroot%_pkgconfigdir/lua5.1-cjson.pc
subst 's|@LIBDIR@|%_libdir|g; s|@VERSION@|%version|g' %buildroot%_pkgconfigdir/lua5.1-cjson.pc

%check
LUA_CPATH='./?.so;;' lua5.1 -e 'local j = require "cjson"; assert(j.decode(j.encode({ok=true})).ok)'

%files
%doc LICENSE README.md
%_libdir/lua/5.1/cjson.so
%_libdir/lua/5.1/cjson/
%_datadir/lua/5.1/cjson/

%files -n liblua5.1-cjson-devel
%_includedir/lua5.1-cjson/
%_libdir/liblua5.1-cjson.a
%_pkgconfigdir/lua5.1-cjson.pc

%changelog
* Sun Dec 20 2026 Vitaly Lipatov <lav@altlinux.ru> 2.1.0.20-alt1
- initial build for Sisyphus

