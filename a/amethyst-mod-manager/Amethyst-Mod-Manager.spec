%define _unpackaged_files_terminate_build 1
%define oname io.github.Amethyst.ModManager

Name: amethyst-mod-manager
Version: 2.6.6
Release: alt1

Summary: A Linux native mod manager for a variety of games
License: GPL-3.0-or-later
Group: Games/Other

Url: https://github.com/ChrisDKN/Amethyst-Mod-Manager
Vcs: https://github.com/ChrisDKN/Amethyst-Mod-Manager

Source: %name-%version.tar
Source1: vendor.tar

Patch: runapp.patch

ExcludeArch: %ix86

Requires: python3-module-certifi

BuildRequires(pre): rpm-macros-meson
BuildRequires(pre): rpm-build-python3
BuildRequires(pre): rpm-build-gir
BuildRequires(pre): rpm-macros-rust
BuildRequires: meson
BuildRequires: rpm-build-rust
BuildRequires: /usr/bin/appstreamcli
BuildRequires: libsqlite3-devel

%description
%summary.

%prep
%setup -a1
%patch -p0
%rust_prep

%build
pushd native/amethyst_filegraph
export LIBSQLITE3_SYS_USE_PKG_CONFIG=1
%rust_build
popd
mv native/amethyst_filegraph/target/release/libamethyst_filegraph.so \
    src/amethyst_filegraph.abi3.so
%meson
%meson_build

%install
%meson_install
install -d %buildroot%python3_sitelibdir/%name
mv -fv %buildroot/usr/lib/python3/site-packages/* %buildroot%python3_sitelibdir/%name/
rm -rf %buildroot/usr/lib

%files
%doc *.md Changelog.txt
%_bindir/*
%_desktopdir/%oname.desktop
%_iconsdir/hicolor/*/apps/%oname.png
%_datadir/metainfo/%oname.metainfo.xml
%python3_sitelibdir/%name
%exclude %_datadir/licenses
%exclude %_datadir/doc/

%changelog
* Tue Dec 22 2026 Aleksandr Shamaraev <shad@altlinux.org> 2.6.6-alt1
- 2.6.5 -> 2.6.6

* Sat Dec 12 2026 Aleksandr Shamaraev <shad@altlinux.org> 2.6.5-alt1
- 2.6.4 -> 2.6.5

* Thu Nov 19 2026 Aleksandr Shamaraev <shad@altlinux.org> 2.6.4-alt1
- 2.6.3 -> 2.6.4

* Sun Nov 08 2026 Aleksandr Shamaraev <shad@altlinux.org> 2.6.3-alt1
- 2.6.2 -> 2.6.3

* Sat Nov 07 2026 Aleksandr Shamaraev <shad@altlinux.org> 2.6.2-alt1
- 2.6.1 -> 2.6.2

* Tue Nov 03 2026 Aleksandr Shamaraev <shad@altlinux.org> 2.6.1-alt1
- 2.6.0 -> 2.6.1

* Fri Oct 30 2026 Aleksandr Shamaraev <shad@altlinux.org> 2.6.0-alt1
- 2.5.5 -> 2.6.0

* Mon Oct 19 2026 Aleksandr Shamaraev <shad@altlinux.org> 2.5.5-alt1
- 2.5.4 -> 2.5.5

* Sun Oct 11 2026 Aleksandr Shamaraev <shad@altlinux.org> 2.5.4-alt1
- 2.5.3 -> 2.5.4

* Sun Oct 04 2026 Aleksandr Shamaraev <shad@altlinux.org> 2.5.3-alt1
- 2.5.2 -> 2.5.3

* Fri Sep 25 2026 Aleksandr Shamaraev <shad@altlinux.org> 2.5.2-alt1
- 2.5.1 -> 2.5.2

* Fri Sep 25 2026 Aleksandr Shamaraev <shad@altlinux.org> 2.5.1-alt1
- 2.5.0 -> 2.5.1

* Fri Sep 18 2026 Aleksandr Shamaraev <shad@altlinux.org> 2.5.0-alt1
- 2.4.3 -> 2.5.0

* Wed Sep 09 2026 Aleksandr Shamaraev <shad@altlinux.org> 2.4.3-alt1
- 2.4.2 -> 2.4.3

* Mon Sep 07 2026 Aleksandr Shamaraev <shad@altlinux.org> 2.4.2-alt1
- 2.4.1 -> 2.4.2

* Sun Sep 06 2026 Aleksandr Shamaraev <shad@altlinux.org> 2.4.1-alt1
- 2.4.0 -> 2.4.1

* Tue Sep 01 2026 Aleksandr Shamaraev <shad@altlinux.org> 2.4.0-alt1
- 2.3.0 -> 2.4.0

* Wed Aug 26 2026 Aleksandr Shamaraev <shad@altlinux.org> 2.3.0-alt1
- Initial build.
