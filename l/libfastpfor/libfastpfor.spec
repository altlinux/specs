%{?optflags_lto:%global optflags_lto %optflags_lto -ffat-lto-objects}
Name: libfastpfor
Version: 0.5.2
Release: alt1

Summary: The FastPFOR C++ library: Fast integer compression

License: Apache-2.0
Group: Text tools
Url: https://github.com/lemire/FastPFor

# Source-url: https://github.com/lemire/FastPFor/archive/refs/tags/v%version.tar.gz
Source: %name-%version.tar

Source1: CMakeLists.txt
Patch1: %name-add-needPaddingTo128Bits.patch

BuildRequires(pre): rpm-macros-cmake
BuildRequires: rpm-build-cmake gcc-c++

BuildRequires: libsnappy-devel

ExclusiveArch: x86_64

%add_optflags -fPIC


%description
The FastPFOR C++ library: Fast integer compression.

%package devel
Summary: Header files for %name
Group: Development/Other
#Requires: %name = %EVR

%description devel
Header files for %name.

%prep
%setup
%patch1 -p1
cp -fv %SOURCE1 .

%build
%cmake_insource

%install
%makeinstall_std
# hack
mv %buildroot/usr/lib %buildroot%_libdir/
mv %buildroot/%_libdir/Release/*.a %buildroot%_libdir/
subst "s|/lib/Release|/%_lib|" %buildroot%_libdir/cmake/FastPFOR/*.cmake

%files devel
%doc AUTHORS README.md TODO.md
%_libdir/*.a
%_libdir/cmake/
%_includedir/fastpfor/

%changelog
* Sat Nov 28 2026 Vitaly Lipatov <lav@altlinux.ru> 0.5.2-alt1
- new version 0.5.2
- replace cmake with rpm-build-cmake for build macros.

* Tue Oct 06 2026 Vitaly Lipatov <lav@altlinux.ru> 0.5.1-alt1
- new version 0.5.1

* Fri Jul 17 2026 Vitaly Lipatov <lav@altlinux.ru> 0.5.0-alt1
- new version 0.5.0

* Tue Mar 31 2026 Vitaly Lipatov <lav@altlinux.ru> 0.4.0-alt1
- new version 0.4.0 (identical sources to 0.3.1)
- add needPaddingTo128Bits for manticore-columnar compatibility (patch)

* Fri Mar 06 2026 Vitaly Lipatov <lav@altlinux.ru> 0.3.1-alt1
- new version 0.3.1

* Sat Jan 25 2025 Vitaly Lipatov <lav@altlinux.ru> 0.3.0-alt1
- new version 0.3.0 (with rpmrb script)

* Tue Dec 03 2024 Vitaly Lipatov <lav@altlinux.ru> 0.2.0-alt1
- new version 0.2.0 (with rpmrb script)

* Tue Dec 14 2021 Vitaly Lipatov <lav@altlinux.ru> 0.1.9-alt1
- initial build for ALT Sisyphus
