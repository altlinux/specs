Name: lanmessenger
Version: 1.3.39
Release: alt1

Summary: LAN Messenger for Windows, Mac, Linux
License: GPLv3+
Group: Other

Url: https://github.com/lanmessenger/lanmessenger
Source: %name-%version.tar
Patch0: lanmessenger-alt-use-system-l10n.patch
Patch1: lanmessenger-alt-dirs.patch

BuildRequires: cmake
BuildRequires: rpm-build-ninja
BuildRequires: gcc-c++
BuildRequires: qt6-base-devel
BuildRequires: qt6-multimedia-devel
BuildRequires: qt6-tools
BuildRequires: qt6-tools-devel
BuildRequires: qt6-sql
BuildRequires: qt6-translations
BuildRequires: libssl-devel

Provides: lmc = %EVR

%description
%summary

%prep
%setup
%autopatch -p1
%ifarch %e2k
# strip UTF-8 BOM for lcc < 1.24
find -type f -print0 -name '*.cpp' -o -name '*.hpp' -o -name '*.cc' -o -name '*.h' |
	xargs -r0 sed -ri 's,^\xEF\xBB\xBF,,'
%endif

%build
%cmake -GNinja \
       -DLMC_VERSION=%version \
       -DLMC_RUNTIME_DIR=%_datadir/lmc \
       -DLMC_QT_TRANSLATIONS_DIR=%_qt6_translationdir
%ninja_build -C "%_cmake__builddir"

%install
%ninja_install -C "%_cmake__builddir"
cp -a setup/linux/package/usr/* %buildroot%_prefix/
rm -rf %buildroot%_libexecdir/debug

%files
%doc README.md
%_bindir/*
%_datadir/lmc
%_desktopdir/*.desktop
%_iconsdir/hicolor/*/*/*.png
%_pixmapsdir/*.xpm
%_datadir/metainfo/*.xml

%changelog
* Tue Dec 15 2026 Andrey Cherepanov <cas@altlinux.org> 1.3.39-alt1
- New version.
- Packaged menu item and icons.
- Packaged localization (ALT #60331).
- Packaged sound files (ALT #60332).
- Built with Qt6.

* Wed Nov 04 2026 Andrey Cherepanov <cas@altlinux.org> 1.3.19-alt1
- New version.

* Fri Oct 30 2026 Andrey Cherepanov <cas@altlinux.org> 1.3.17-alt1
- New version.

* Thu Oct 29 2026 Andrey Cherepanov <cas@altlinux.org> 1.3.15-alt1
- New version.

* Mon Oct 26 2026 Andrey Cherepanov <cas@altlinux.org> 1.3.11-alt1
- New version.

* Tue Oct 20 2026 Andrey Cherepanov <cas@altlinux.org> 1.3.9-alt1
- New version.

* Mon Oct 19 2026 Andrey Cherepanov <cas@altlinux.org> 1.3.7-alt1
- New version.

* Sat Oct 17 2026 Andrey Cherepanov <cas@altlinux.org> 1.3.5-alt1
- New version.

* Sun Oct 11 2026 Andrey Cherepanov <cas@altlinux.org> 1.3.3-alt1
- New version.

* Wed Oct 07 2026 Andrey Cherepanov <cas@altlinux.org> 1.3.1-alt1
- New version.

* Wed Oct 07 2026 Andrey Cherepanov <cas@altlinux.org> 1.3.0-alt1
- New version.

* Sat Oct 12 2019 Michael Shigorin <mike@altlinux.org> 1.2.39-alt2
- E2K: strip UTF-8 BOM for lcc < 1.24
- Minor spec cleanup.

* Tue Dec 25 2018 Andrey Cherepanov <cas@altlinux.org> 1.2.39-alt1
- New version.

* Fri May 18 2018 Andrey Cherepanov <cas@altlinux.org> 1.2.37-alt1
- Initial build for Sisyphus
