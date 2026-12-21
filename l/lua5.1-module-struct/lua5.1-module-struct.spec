%{?optflags_lto:%global optflags_lto %optflags_lto -ffat-lto-objects}

Name: lua5.1-module-struct
Version: 0.3
Release: alt1
Summary: Packing and unpacking C structures for Lua 5.1 and LuaJIT

License: MIT
Group: Development/Other
Url: https://www.inf.puc-rio.br/~roberto/struct/
# Source-url: https://www.inf.puc-rio.br/~roberto/struct/struct-%version.tar.gz
Source: %name-%version.tar
Source1: lua_struct.h
Source2: lua5.1-struct.pc
Patch: lua5.1-module-struct-c0-negative-size.patch

BuildRequires: liblua5.1-devel lua5.1 gcc pkg-config

%description
Struct converts Lua values to and from binary strings using C structure
layouts, with explicit byte order and alignment control.

%package -n liblua5.1-struct-devel
Summary: Static struct library and header for embedding Lua 5.1
Group: Development/C

%description -n liblua5.1-struct-devel
Position-independent static library exporting luaopen_struct, a C/C++
header and pkg-config metadata. Link with the application's chosen
Lua 5.1 compatible runtime, including LuaJIT.

%prep
%setup
%patch -p1

%build
# Match upstream's integer width on both 32-bit and 64-bit targets.
gcc %optflags -D_POSIX_SOURCE -DSTRUCT_INT='long long' -fPIC $(pkg-config --cflags lua5.1) -c struct.c -o struct.o
gcc %optflags -shared -o struct.so struct.o
ar rcs liblua5.1-struct.a struct.o

%install
install -Dm755 struct.so %buildroot%_libdir/lua/5.1/struct.so
install -Dm644 liblua5.1-struct.a %buildroot%_libdir/liblua5.1-struct.a
install -Dm644 %SOURCE1 %buildroot%_includedir/lua5.1-struct/lua_struct.h
install -Dm644 %SOURCE2 %buildroot%_pkgconfigdir/lua5.1-struct.pc
subst 's|@LIBDIR@|%_libdir|g; s|@VERSION@|%version|g' %buildroot%_pkgconfigdir/lua5.1-struct.pc

%check
LUA_CPATH='./?.so;;' lua5.1 teststruct.lua

%files
%doc struct.c struct.html
%_libdir/lua/5.1/struct.so

%files -n liblua5.1-struct-devel
%_includedir/lua5.1-struct/
%_libdir/liblua5.1-struct.a
%_pkgconfigdir/lua5.1-struct.pc

%changelog
* Sun Dec 20 2026 Vitaly Lipatov <lav@altlinux.ru> 0.3-alt1
- initial build for Sisyphus.

