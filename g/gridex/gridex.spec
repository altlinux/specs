%define _unpackaged_files_terminate_build 1

Name: gridex
Version: 0.1.9
Release: alt1

Summary: A Qt-based database IDE for Linux
License: Apache-2.0
Group: Databases
URL: https://gridex.app
VCS: https://github.com/gridex/gridex

Source: %name-%version.tar
Patch: alt-fix-require-mongoc-cmlist.patch
Patch1: alt-fix-require-hlohmann-json.patch
Patch2: alt-fix-icon-gridex.patch
Patch3: alt-fix-disabled-updates.patch
Patch4: alt-fix-parse-version-gridex.patch

BuildRequires: rpm-build-cmake
BuildRequires: gcc-c++
BuildRequires: qt6-base-devel
BuildRequires: libGL-devel
BuildRequires: pkgconf
BuildRequires: qt6-svg-devel
BuildRequires: libsqlite3-devel
BuildRequires: libsecret-devel
BuildRequires: libpq-devel
BuildRequires: libmariadb-devel
BuildRequires: libhiredis-devel
BuildRequires: libmongoc2-devel
BuildRequires: libbson2-devel
BuildRequires: libmongocxx1-devel
BuildRequires: libssh-devel
BuildRequires: nlohmann-json-devel
BuildRequires: libfreetds-devel
BuildRequires: ImageMagick

%description
Gridex is a native database IDE for Linux built with Qt 6.
It provides a unified interface for working with PostgreSQL,
MySQL, SQLite, Redis, MongoDB, and other database systems.

%prep
%setup
%autopatch -p1

%build
cd linux
%cmake \
    -DGRIDEX_PACKAGE_VERSION=%version \
    -DGRIDEX_BUILD_TESTS=ON
%cmake_build

%check
cd linux
for testbin in bin-tests/*-smoketest; do
    "$testbin"
done

%install
cd linux
%cmake_install
for size in 16 24 32 48 64 128 256 512; do
    install -d %buildroot%_datadir/icons/hicolor/${size}x${size}/apps

    magick packaging/appimage/gridex.png \
        -resize ${size}x${size} \
        %buildroot%_datadir/icons/hicolor/${size}x${size}/apps/gridex.png
done
install -Dm644 packaging/appimage/%name.desktop \
    %buildroot%_datadir/applications/%name.desktop

%files
%_bindir/%name
%_datadir/applications/%name.desktop
%_datadir/icons/hicolor/*/apps/%name.png

%changelog
* Tue Oct 13 2026 Vladislav Eliseev <general@altlinux.org> 0.1.9-alt1
- Initial build for ALT.
