%define _unpackaged_files_terminate_build 1
%define abiversion 1

Name: libime-jyutping
Version: 1.0.19
Release: alt1

Summary: Jyutping input method library and dictionary tools

License: LGPL-2.1-or-later AND GPL-3.0-or-later
Group: System/Internationalization
Url: https://github.com/fcitx/libime-jyutping

# Source-url: https://download.fcitx-im.org/fcitx5/%name/%name-%{version}_dict.tar.zst
Source: %name-%version.tar
Patch0: %name-pkgconfig.patch

BuildRequires(pre): rpm-macros-cmake
BuildRequires: rpm-build-cmake gcc-c++ extra-cmake-modules
BuildRequires: fcitx5-devel
BuildRequires: libime-devel >= 1.1.18
BuildRequires: boost-iostreams-devel libzstd-devel ctest

%description
Libime Jyutping implements the Cantonese Jyutping input method using libime.
This package contains the dictionary conversion tool and Cantonese data.

%package -n %name%abiversion
Summary: Shared library for the Jyutping input method
Group: System/Libraries

%description -n %name%abiversion
Shared library implementing Jyutping input using libime.

%package devel
Summary: Development files for the Jyutping input method library
Group: Development/C++

%description devel
Headers and CMake configuration for developing with libime-jyutping.

%prep
%setup
%patch0 -p1

%build
%cmake -DCMAKE_BUILD_TYPE=Release -DENABLE_ENGINE=OFF -DENABLE_DOC=OFF
%cmake_build

%install
%cmake_install

%check
ctest --test-dir %_cmake__builddir --output-on-failure

%files
%doc README.md LICENSES/*
%_bindir/libime_jyutpingdict
%_libdir/libime/zh_HK.lm
%_libdir/libime/zh_HK.lm.predict
%_datadir/libime/jyutping.dict

%files -n %name%abiversion
%_libdir/libIMEJyutping.so.%abiversion
%_libdir/libIMEJyutping.so.%version

%files devel
%_includedir/LibIME/libime/jyutping/
%_libdir/cmake/LibIMEJyutping/
%_pkgconfigdir/LibIMEJyutping.pc
%_libdir/libIMEJyutping.so

%changelog
* Mon Nov 30 2026 Vitaly Lipatov <lav@altlinux.ru> 1.0.19-alt1
- initial build for Sisyphus (closes: #54622)

