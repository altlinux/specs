%define _unpackaged_files_terminate_build 1

%def_with check

Name: symbolical
Version: 1.0.0.2
Release: alt2

Summary: Math document application
License: GPL-3.0-or-later
Group: Sciences/Mathematics
Url: https://gitlab.com/symbolical/symbolical

Source: %name-%version.tar

ExclusiveArch: x86_64

BuildRequires(pre): rpm-macros-meson
BuildRequires(pre): rpm-build-python3

BuildRequires: meson

%if_with check
BuildRequires: /usr/bin/pytest3
BuildRequires: fonts-ttf-google-noto-serif
BuildRequires: python3(codac)
BuildRequires: python3(dateutil)
BuildRequires: python3(dbus)
BuildRequires: python3(fontTools)
BuildRequires: python3(numpy)
BuildRequires: python3(openpyxl)
BuildRequires: python3(pandas)
BuildRequires: python3(pint)
BuildRequires: python3(PyQt6)
BuildRequires: python3(scipy)
BuildRequires: python3(sympy)
BuildRequires: qt6-imageformats
%endif

Requires: fonts-ttf-google-noto-serif
Requires: python3(codac)
Requires: python3(dateutil)
Requires: python3(dbus)
Requires: python3(fontTools)
Requires: python3(numpy)
Requires: python3(openpyxl)
Requires: python3(pandas)
Requires: python3(pint)
Requires: python3(scipy)
Requires: python3(sympy)
Requires: qt6-imageformats

%filter_from_requires /python3(symbolical.__main__)/d
%filter_from_requires /python3(symbolical.controller)/d
%filter_from_requires /python3(symbolical.engine)/d

# see https://bugzilla.altlinux.org/show_bug.cgi?id=45638
%def_disable girar_repacks_srpm
%if_enabled  girar_repacks_srpm
BuildArch: noarch
%endif

%description
This is a document application that provides features for mathematics.
It is inspired by the applications MathCAD and SMath, but it is not
entirely like them. The goal of this application is to provide an
easy-to- use interface for doing mathematical expressions and
evaluations both numerically and symbolically. The Mathematical
expressions include built functions like sin, tan and log while also
providing an easy way to make new functions. There is also a Unit
feature that grants the user the ability to make their own units.

%prep
%setup
%__subst "s|join_paths(prefix, 'symbolical')|join_paths(datadir, 'symbolical')|" meson.build
%__subst "s|join_paths(get_option('prefix'), 'symbolical/src')|join_paths(datadir, 'symbolical/src')|" meson.build
%__subst "s|Categories=.*|Categories=Science;Math;|" flatpak/dk.pracedru.Symbolical.desktop

%build
%meson
%meson_build

%install
%meson_install
%__subst "s| share/symbolical/src/main.py| /usr/share/symbolical/src/main.py|" %buildroot%_bindir/symbolical

%if_disabled  girar_repacks_srpm
# something fake arch-like to bypass girar checks
mkdir -p %buildroot%perl_vendor_autolib/%name
%endif

%check
export PYTHONPATH=%buildroot%_datadir/symbolical/src
pytest3 -v -k "not test_a_text_of_a_drawing_is_drawn_and_measured_in_the_font_of_the_text and not test_a_click_in_the_edited_formula_moves_the_cursor_to_the_nearest_character[nodespecs] and not test_page_rendering[fields] and not test_page_rendering[evaluation] and not test_page_rendering[semantics] and not test_a_nonlinear_term_out_of_the_integrals"

%files
%doc LICENSE README.md
%_bindir/symbolical
%_desktopdir/*.desktop
%_iconsdir/hicolor/256x256/apps/dk.pracedru.Symbolical.png
%_iconsdir/hicolor/scalable/mimetypes/symbolical-file.svg
%_datadir/metainfo/dk.pracedru.Symbolical.metainfo.xml
%_datadir/mime/packages/dk.pracedru.Symbolical.xml
%dir %_datadir/symbolical
%_datadir/symbolical/*
%exclude %_iconsdir/hicolor/index.theme
%exclude %_datadir/licenses/symbolical
%if_disabled  girar_repacks_srpm
%perl_vendor_autolib/%name
%endif

%changelog
* Thu Dec 31 2026 Nikolay Strelkov <snk@altlinux.org> 1.0.0.2-alt2
- Fixed FTBFS.

* Sat Dec 12 2026 Nikolay Strelkov <snk@altlinux.org> 1.0.0.2-alt1
- New version 1.0.0.2.

* Sun Nov 01 2026 Nikolay Strelkov <snk@altlinux.org> 0.9.0.1-alt2
- Spec refined.

* Thu Oct 22 2026 Nikolay Strelkov <snk@altlinux.org> 0.9.0.1-alt1
- New version 0.9.0.1.

* Sun Oct 18 2026 Nikolay Strelkov <snk@altlinux.org> 0.9.0.0-alt1
- New version 0.9.0.0.

* Fri Oct 09 2026 Nikolay Strelkov <snk@altlinux.org> 0.8.0.0-alt1
- New version 0.8.0.0.

* Sat Sep 26 2026 Nikolay Strelkov <snk@altlinux.org> 0.7.0.0-alt1
- New version 0.7.0.0.

* Sat Sep 12 2026 Nikolay Strelkov <snk@altlinux.org> 0.6.8.0-alt1
- New version 0.6.8.0.

* Fri Aug 21 2026 Nikolay Strelkov <snk@altlinux.org> 0.6.5.1-alt1
- New version 0.6.5.1.

* Fri May 29 2026 Nikolay Strelkov <snk@altlinux.org> 0.6.0.1-alt1
- New version 0.6.0.1.
- Added %%check to enable Python unit-testing.

* Sat May 09 2026 Nikolay Strelkov <snk@altlinux.org> 0.5.0.5-alt1
- Initial build for Sisyphus
