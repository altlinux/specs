%define target x86_64-pc-cygwin
%define sysroot %_prefix/libexec/cygwin/%target/sys-root
%define target_prefix %sysroot/usr

Name: cygwin-libpng
Version: 1.6.59
Release: alt1

Summary: PNG library for Cygwin x86_64

License: Libpng
Group: Development/C
URL: https://www.libpng.org/pub/png/libpng.html
BuildArch: noarch
# Source-url: https://downloads.sourceforge.net/libpng/libpng-%version.tar.xz
Source: %name-%version.tar
BuildRequires: cygwin64-filesystem cygwin64-binutils cygwin64-gcc cygwin64-zlib
%brp_strip_none %target_prefix/*
%add_verify_elf_skiplist %target_prefix/*

%description
PNG reference library cross compiled from source for Cygwin x86_64.

%package -n cygwin64-libpng
Summary: PNG target library and development files for x86_64-pc-cygwin
Group: Development/C

%description -n cygwin64-libpng
Cygwin PNG DLL, headers and libraries for cross development.

%prep
%setup

%build
export PKG_CONFIG=%target-pkg-config
export PKG_CONFIG_SYSROOT_DIR=%sysroot
export PKG_CONFIG_LIBDIR=%target_prefix/lib/pkgconfig
export AR=%target-gcc-ar NM=%target-gcc-nm RANLIB=%target-gcc-ranlib
CFLAGS="-O2 -g -pipe" %configure --build=%_build --host=%target --prefix=/usr --libdir=/usr/lib \
    --enable-shared --enable-static
%make_build

%install
%make_install DESTDIR=%buildroot%sysroot install
find %buildroot -name '*.la' -delete
rm -f %buildroot%target_prefix/bin/*.exe
rm -rf %buildroot%target_prefix/share/man

%files -n cygwin64-libpng
%doc LICENSE README
%target_prefix/bin/cygpng*.dll
%target_prefix/bin/*-config
%target_prefix/include/*
%target_prefix/lib/*

%changelog
* Wed Nov 25 2026 Vitaly Lipatov <lav@altlinux.ru> 1.6.59-alt1
- initial build for Sisyphus.

