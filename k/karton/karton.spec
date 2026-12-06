%define _unpackaged_files_terminate_build 1
%define oname org.kde.karton

Name: karton
Version: 20261205
Release: alt1

Summary: A libvirt-based Virtual Machine Manager for KDE

License: GPL-3.0-or-later and CC0-1.0 and BSD-2-Clause and CC-BY-SA-4.0 and BSD-3-Clause and GPL-2.0-or-later
Group: Emulators

Url: https://invent.kde.org/system/karton
Vcs: https://invent.kde.org/system/karton

Source: %name-%version.tar

Patch: karton-alt-fixes.patch

Requires: libvirt-daemon-driver-qemu 
Requires: qemu

BuildRequires(pre): rpm-build-kf6
BuildRequires: cmake
BuildRequires: extra-cmake-modules
BuildRequires: libvirt-devel
BuildRequires: libosinfo-devel
BuildRequires: qt6-base-devel
BuildRequires: qt6-declarative-devel
BuildRequires: qt6-multimedia-devel
BuildRequires: pkgconfig(glib-2.0)
BuildRequires: pkgconfig(spice-client-glib-2.0)
BuildRequires: pkgconfig(libpcre2-8)
BuildRequires: kf6-kirigami-devel
BuildRequires: kf6-kcoreaddons-devel
BuildRequires: kf6-ki18n-devel
BuildRequires: kf6-qqc2-desktop-style-devel
BuildRequires: pkgconfig(libffi)
BuildRequires: kf6-kiconthemes-devel
BuildRequires: qml6(org.kde.kirigami)
BuildRequires: kf6-kio-devel
BuildRequires: kf6-kirigami-addons-devel

%description
%summary.

%prep
%setup
%patch -p1

%build
%K6cmake
%K6make

%install
%K6install

for locale in po/*; do
 mkdir -p %buildroot%_datadir/locale/${locale}/LC_MESSAGES
 msgfmt -o "%buildroot%_datadir/locale/${locale}/LC_MESSAGES/%name.mo" "${locale}/%name.po"
done
mv -v %buildroot%_datadir/locale/po/* %buildroot%_datadir/locale/
rm -rv %buildroot%_datadir/locale/po

%find_lang --all-name %name

%files -f %name.lang
%_bindir/%name
%_desktopdir/%oname.desktop
%_iconsdir/hicolor/*/apps/*.svg
%_datadir/qlogging-categories?/%name.categories
%doc *.md LICENSES

%changelog
* Mon Dec 07 2026 Aleksandr Shamaraev <shad@altlinux.org> 20261205-alt1
- updated to git.8ee63c0d78
- builded with locales

* Thu Dec 03 2026 Aleksandr Shamaraev <shad@altlinux.org> 20261202-alt1
- updated to git.cf276c334e

* Sun Nov 29 2026 Aleksandr Shamaraev <shad@altlinux.org> 20261129-alt1
- updated to git.277b4b1562

* Fri Oct 16 2026 Aleksandr Shamaraev <shad@altlinux.org> 20260905-alt1
- updated to git.08e13cf129
- changed URL && Vcs
- fixed: Karton process does not complete (thnx rider@) (ALT #56270)

* Tue Aug 11 2026 Aleksandr Shamaraev <shad@altlinux.org> 20260804-alt1
- updated to git.bd0e933af4

* Sun Sep 14 2025 Aleksandr Shamaraev <shad@altlinux.org> 20250722-alt1
- Initial build for ALT Linux.

