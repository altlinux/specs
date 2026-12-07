%def_disable snapshot

%define _libexecdir %_prefix/libexec
%define _name vte
%define xdg_name org.gnome.Vte
%define ver_major 0.84
%define api_ver 2.91
# bindigs version for -gtk4 library
%define bind_ver 3.91

Name: %{_name}3
Version: %ver_major.3
Release: alt2

%def_disable static
%def_enable gtk3
%def_enable gtk4
%def_enable introspection
%def_enable docs
%def_disable glade
%ifarch %ix86 armh
%def_disable check
%else
%def_enable check
%endif
# removed in 0.69
%def_disable sixel

Summary: Terminal emulator widget for use with GTK+
License: LGPL-3.0-or-later
Group: Terminals
Url: https://www.gnome.org/

Vcs: https://gitlab.gnome.org/GNOME/vte.git

Requires: lib%name = %EVR

%if_disabled snapshot
Source: ftp://ftp.gnome.org/pub/gnome/sources/%_name/%ver_major/%_name-%version.tar.xz
%else
Source: %_name-%version.tar
%endif

%define gtk3_ver 3.24.0
%define gtk4_ver 4.14
%define glib_ver 2.72.0
%define pango_ver 1.22
%define gir_ver 0.10.2
%define tls_ver 3.2.7
%define pcre_ver 10.21
%define lz4_ver 1.9
%define simdutf_ver 6.2.0
%define fmt_ver 11.0.0

BuildRequires(pre): rpm-macros-meson rpm-build-gir rpm-build-systemd
BuildRequires: meson gcc-c++ gperf
BuildRequires: libncurses-devel libcairo-devel
BuildRequires: libgio-devel >= %glib_ver
%{?_enable_gtk3:BuildRequires: libgtk+3-devel >= %gtk3_ver}
%{?_enable_gtk4:BuildRequires: libgtk4-devel >= %gtk4_ver}
BuildRequires: libpango-devel >= %pango_ver
BuildRequires: libgnutls-devel >= %tls_ver
BuildRequires: libfribidi-devel
BuildRequires: libpcre2-devel >= %pcre_ver
BuildRequires: vala-tools libvala-devel
BuildRequires: pkgconfig(liblz4) >= %lz4_ver
BuildRequires: libfast_float-devel
BuildRequires: pkgconfig(systemd)
BuildRequires: pkgconfig(fmt) >= %fmt_ver
BuildRequires: pkgconfig(simdutf) >= %simdutf_ver
%{?_enable_glade:BuildRequires: libgladeui2.0-devel}
%{?_enable_introspection:BuildRequires: gobject-introspection-devel >= %gir_ver %{?_enable_gtk3:libgtk+3-gir-devel}
%{?_enable_gtk4:BuildRequires:libgtk4-gir-devel}}
%{?_enable_docs:BuildRequires: gi-docgen}

%description
VTE is a terminal emulator widget for use with GTK+3

%if_enabled gtk4
%package gtk4
Summary: VTE Terminal for GTK4
Group: Terminals
Requires: lib%name-gtk4 = %EVR

%description gtk4
GTK4-based VTE terminal emulator
%endif

%package -n lib%name-common
Summary: Common files for VTE libraries
Group: System/Libraries

%description -n lib%name-common
VTE is a terminal emulator widget. This package contains files shared
between VTE libraries built against different toolkits: shell
integration scripts, helper binaries and translations.

%package -n lib%name
Summary: Terminal emulator widget library for use with GTK+3
Group: System/Libraries
Requires: lib%name-common = %EVR

%description -n lib%name
VTE is a terminal emulator widget for use with GTK+3.
This package contains the VTE shared libraries.

%if_enabled gtk4
%package -n lib%name-gtk4
Summary: VTE terminal emulator widget library for GTK4
Group: System/Libraries
Requires: lib%name-common = %EVR

%description -n lib%name-gtk4
VTE is a terminal emulator widget. This package contains the GTK4
version of the VTE shared libraries.
%endif

%package -n lib%name-devel
Summary: Development files for VTE
Group: Development/C
Requires: lib%name = %EVR

%description -n lib%name-devel
VTE is a terminal emulator widget for use with GTK+3. This package
contains the files needed for building applications using VTE.

%package -n lib%name-devel-doc
Summary: Development documentation for VTE
Group: Development/Documentation
BuildArch: noarch
Conflicts: lib%name-devel < %version

%description -n lib%name-devel-doc
API documentation for the VTE library.
VTE is a terminal emulator widget for use with GTK+3.

%if_enabled static
%package -n lib%name-devel-static
Summary: Static libraries for VTE
Group: Development/C
Requires: lib%name-devel = %EVR

%description -n lib%name-devel-static
VTE is a terminal emulator widget for use with GTK+3. This package
contains the libraries needed for building applications statically
linked with VTE.
%endif  # enabled static

%package -n lib%name-gir
Summary: GObject introspection data for the %name library
Group: System/Libraries
Requires: lib%name = %EVR

%description -n lib%name-gir
GObject introspection data for the %name library

%package -n lib%name-gir-devel
Summary: GObject introspection devel data for the %name
Group: System/Libraries
BuildArch: noarch
Requires: lib%name-gir = %EVR
Requires: lib%name-devel = %EVR

%description -n lib%name-gir-devel
GObject introspection devel data for the %name library

%if_enabled gtk4
%package -n lib%name-gtk4-devel
Summary: Development files for the GTK4 version of VTE
Group: Development/C
Requires: lib%name-gtk4 = %EVR

%description -n lib%name-gtk4-devel
VTE is a terminal emulator widget. This package contains the files
needed for building applications using the GTK4 version of VTE.
%endif

%if_enabled docs
%if_enabled gtk4
%package -n lib%name-gtk4-devel-doc
Summary: Development documentation for the GTK4 version of VTE
Group: Development/Documentation
BuildArch: noarch

%description -n lib%name-gtk4-devel-doc
API documentation for the GTK4 version of the VTE library.
%endif
%endif

%if_enabled static
%if_enabled gtk4
%package -n lib%name-gtk4-devel-static
Summary: Static libraries for the GTK4 version of VTE
Group: Development/C
Requires: lib%name-gtk4-devel = %EVR

%description -n lib%name-gtk4-devel-static
This package contains the GTK4 version of the VTE static library,
needed for building applications statically linked with VTE.
%endif
%endif

%if_enabled introspection
%if_enabled gtk4
%package -n lib%name-gtk4-gir
Summary: GObject introspection data for the %name GTK4 library
Group: System/Libraries
Requires: lib%name-gtk4 = %EVR

%description -n lib%name-gtk4-gir
GObject introspection data for the %name GTK4 library

%package -n lib%name-gtk4-gir-devel
Summary: GObject introspection devel data for the %name GTK4 library
Group: System/Libraries
BuildArch: noarch
Requires: lib%name-gtk4-gir = %EVR
Requires: lib%name-gtk4-devel = %EVR

%description -n lib%name-gtk4-gir-devel
GObject introspection devel data for the %name GTK4 library
%endif
%endif


%define pkgdocdir %_docdir/%name-%version

%prep
%setup -n %_name-%version
%ifarch %e2k
# fixes "multiple definition of" error at linking
sed -i "1i #define set_child_setup set_child_setup2" src/spawn.cc
# unsupported as of lcc 1.29.12 (mcst#9592)
sed -i '/-fdirectives-only/d' src/meson.build
%endif

%build
%meson \
    %{subst_enable_meson_bool gtk3 gtk3} \
    %{subst_enable_meson_bool gtk4 gtk4} \
    %{subst_enable_meson_bool introspection gir} \
    %{subst_enable_meson_bool docs docs} \
    %{subst_enable_meson_bool glade glade}
%nil
%meson_build

%install
%meson_install
# fix permissions
chmod 755 %buildroot%_sysconfdir/profile.d/vte.sh

install -d -m755 %buildroot%pkgdocdir
install -p -m644 AUTHORS README.md %buildroot%pkgdocdir/
install -p -m644 doc/*.txt %buildroot%pkgdocdir/

%find_lang %_name-%api_ver --output=%name.lang

%check
%__meson_test

%files
%_bindir/%_name-%api_ver
%_desktopdir/%xdg_name.App.Gtk3.desktop
%_datadir/xdg-terminals/%xdg_name.App.Gtk3.desktop

%if_enabled gtk4
%files gtk4
%_bindir/%_name-%api_ver-gtk4
%_desktopdir/%xdg_name.App.Gtk4.desktop
%_datadir/xdg-terminals/%xdg_name.App.Gtk4.desktop
%endif

%files -n lib%name-common -f %name.lang
%_sysconfdir/profile.d/vte.*sh
%_libexecdir/vte-urlencode-cwd
%_userunitdir/vte-spawn-.scope.d/defaults.conf

%files -n lib%name
%dir %pkgdocdir
%pkgdocdir/AUTHORS
%pkgdocdir/README.md
%_libdir/lib%_name-%api_ver.so.*

%if_enabled gtk4
%files -n lib%name-gtk4
%_libdir/lib%_name-%api_ver-gtk4.so.*
%endif

%files -n lib%name-devel
%pkgdocdir/*.txt
%_includedir/%_name-%api_ver
%_libdir/lib%_name-%api_ver.so
%_pkgconfigdir/%_name-%api_ver.pc
%_vapidir/%_name-%api_ver.*
%if_enabled glade
%_datadir/glade/catalogs/vte-%api_ver.xml
%_datadir/glade/pixmaps/hicolor/*x*/actions/widget-vte-terminal.png
%endif

%if_enabled gtk4
%files -n lib%name-gtk4-devel
%_includedir/%_name-%api_ver-gtk4
%_libdir/lib%_name-%api_ver-gtk4.so
%_pkgconfigdir/%_name-%api_ver-gtk4.pc
%_vapidir/%_name-%api_ver-gtk4.*
%endif

%if_enabled docs
%files -n lib%name-devel-doc
%_datadir/doc/%_name-%api_ver

%if_enabled gtk4
%files -n lib%name-gtk4-devel-doc
%_datadir/doc/%_name-%api_ver-gtk4
%endif
%endif

%if_enabled static
%files -n lib%name-devel-static
%_libdir/lib%_name-%api_ver.a

%if_enabled gtk4
%files -n lib%name-gtk4-devel-static
%_libdir/lib%_name-%api_ver-gtk4.a
%endif
%endif	# enabled static

%if_enabled introspection
%files -n lib%name-gir
%_typelibdir/Vte-%api_ver.typelib

%files -n lib%name-gir-devel
%_girdir/Vte-%api_ver.gir

%if_enabled gtk4
%files -n lib%name-gtk4-gir
%_typelibdir/Vte-%bind_ver.typelib

%files -n lib%name-gtk4-gir-devel
%_girdir/Vte-%bind_ver.gir
%endif
%endif

%changelog
* Mon Dec 07 2026 Yuri N. Sedunov <aris@altlinux.org> 0.84.3-alt2
- gtk4 library split out into libvte3-gtk4 subpackage
  (devel/gir/devel-doc/static subpackages included) (ALT #60086)
- introduced libvte3-common subpackage for files shared between
  gtk3 and gtk4 libraries (shell integration, helper binaries,
  translations)
- dropped empty utils subpackage
- co-authored with Alice AI :)

* Sat Dec 05 2026 Yuri N. Sedunov <aris@altlinux.org> 0.84.3-alt1
- 0.84.3

* Sun Nov 22 2026 Yuri N. Sedunov <aris@altlinux.org> 0.84.2-alt1
- 0.84.2

* Sun Aug 09 2026 Yuri N. Sedunov <aris@altlinux.org> 0.84.1-alt1
- 0.84.1

* Sun Mar 15 2026 Yuri N. Sedunov <aris@altlinux.org> 0.84.0-alt1
- 0.84.0

* Sat Jan 03 2026 Yuri N. Sedunov <aris@altlinux.org> 0.82.3-alt1
- 0.82.3

* Sun Nov 23 2025 Yuri N. Sedunov <aris@altlinux.org> 0.82.2-alt1
- 0.82.2

* Tue Oct 21 2025 Yuri N. Sedunov <aris@altlinux.org> 0.82.1-alt1.1
- new vte3-gtk4 subpackage (ALT #56524)

* Tue Oct 14 2025 Yuri N. Sedunov <aris@altlinux.org> 0.82.1-alt1
- 0.82.1

* Sun Sep 14 2025 Yuri N. Sedunov <aris@altlinux.org> 0.82.0-alt1
- 0.82.0

* Sat Aug 09 2025 Yuri N. Sedunov <aris@altlinux.org> 0.80.3-alt1.2
- disabled glade support

* Fri Jul 11 2025 Yuri N. Sedunov <aris@altlinux.org> 0.80.3-alt1.1
- fixed buils for E2K (ilyakurdyukov@)

* Sun Jun 29 2025 Yuri N. Sedunov <aris@altlinux.org> 0.80.3-alt1
- 0.80.3

* Sun May 25 2025 Yuri N. Sedunov <aris@altlinux.org> 0.80.2-alt1
- 0.80.2

* Sun Apr 13 2025 Yuri N. Sedunov <aris@altlinux.org> 0.80.1-alt1
- 0.80.1

* Sun Mar 16 2025 Yuri N. Sedunov <aris@altlinux.org> 0.80.0-alt1
- 0.80.0

* Sun Mar 02 2025 Yuri N. Sedunov <aris@altlinux.org> 0.78.4-alt1
- 0.78.4

* Sat Jan 25 2025 Yuri N. Sedunov <aris@altlinux.org> 0.78.3-alt1
- 0.78.3

* Sun Nov 24 2024 Yuri N. Sedunov <aris@altlinux.org> 0.78.2-alt1
- 0.78.2

* Mon Oct 21 2024 Yuri N. Sedunov <aris@altlinux.org> 0.78.1-alt1
- 0.78.1

* Sun Sep 15 2024 Yuri N. Sedunov <aris@altlinux.org> 0.78.0-alt1
- 0.78.0

* Fri Aug 09 2024 Yuri N. Sedunov <aris@altlinux.org> 0.76.4-alt1
- 0.76.4

* Mon Jun 03 2024 Yuri N. Sedunov <aris@altlinux.org> 0.76.3-alt1
- 0.76.3

* Sun May 26 2024 Yuri N. Sedunov <aris@altlinux.org> 0.76.2-alt1
- 0.76.2

* Mon Apr 22 2024 Yuri N. Sedunov <aris@altlinux.org> 0.76.1-alt1
- 0.76.1

* Sun Mar 17 2024 Yuri N. Sedunov <aris@altlinux.org> 0.76.0-alt1
- 0.76.0

* Sat Dec 16 2023 Yuri N. Sedunov <aris@altlinux.org> 0.74.2-alt1
- 0.74.2

* Fri Oct 20 2023 Yuri N. Sedunov <aris@altlinux.org> 0.74.1-alt1
- 0.74.1

* Mon Sep 18 2023 Yuri N. Sedunov <aris@altlinux.org> 0.74.0-alt1
- 0.74.0

* Fri Jun 02 2023 Yuri N. Sedunov <aris@altlinux.org> 0.72.2-alt1
- 0.72.2

* Sun Apr 16 2023 Yuri N. Sedunov <aris@altlinux.org> 0.72.1-alt1
- 0.72.1

* Sat Mar 18 2023 Yuri N. Sedunov <aris@altlinux.org> 0.72.0-alt1
- 0.72.0

* Sun Feb 12 2023 Yuri N. Sedunov <aris@altlinux.org> 0.70.3-alt1
- 0.70.3

* Sat Dec 03 2022 Yuri N. Sedunov <aris@altlinux.org> 0.70.2-alt1
- 0.70.2

* Sat Oct 22 2022 Yuri N. Sedunov <aris@altlinux.org> 0.70.1-alt1
- 0.70.1

* Tue Sep 20 2022 Yuri N. Sedunov <aris@altlinux.org> 0.70.0-alt1
- 0.70.0

* Sun Mar 27 2022 Yuri N. Sedunov <aris@altlinux.org> 0.68.0-alt1
- 0.68.0

* Mon Mar 07 2022 Yuri N. Sedunov <aris@altlinux.org> 0.67.90-alt1
- 0.67.90

* Sat Dec 04 2021 Yuri N. Sedunov <aris@altlinux.org> 0.66.2-alt1
- 0.66.2

* Sat Oct 30 2021 Yuri N. Sedunov <aris@altlinux.org> 0.66.1-alt1
- 0.66.1

* Wed Sep 22 2021 Yuri N. Sedunov <aris@altlinux.org> 0.66.0-alt1
- 0.66.0

* Wed Sep 15 2021 Yuri N. Sedunov <aris@altlinux.org> 0.64.2-alt2
- updated to 0.64.2-5-g2ea994e2
- updated to use rpm-build-systemd
- fixed build for %%e2k (ilyakurdyukov@)

* Sat Jun 05 2021 Yuri N. Sedunov <aris@altlinux.org> 0.64.2-alt1
- 0.64.2

* Fri Apr 30 2021 Yuri N. Sedunov <aris@altlinux.org> 0.64.1-alt1
- 0.64.1

* Sat Mar 20 2021 Yuri N. Sedunov <aris@altlinux.org> 0.64.0-alt1
- 0.64.0

* Tue Feb 16 2021 Yuri N. Sedunov <aris@altlinux.org> 0.62.3-alt1
- 0.62.3

* Sun Jan 10 2021 Yuri N. Sedunov <aris@altlinux.org> 0.62.2-alt1
- 0.62.2

* Sat Oct 03 2020 Yuri N. Sedunov <aris@altlinux.org> 0.62.1-alt1
- 0.62.1

* Sun Sep 13 2020 Yuri N. Sedunov <aris@altlinux.org> 0.62.0-alt1
- 0.62.0

* Sat May 30 2020 Yuri N. Sedunov <aris@altlinux.org> 0.60.3-alt1
- 0.60.3

* Sun Apr 26 2020 Yuri N. Sedunov <aris@altlinux.org> 0.60.2-alt1
- 0.60.2

* Fri Mar 27 2020 Yuri N. Sedunov <aris@altlinux.org> 0.60.1-alt1
- 0.60.1

* Fri Mar 06 2020 Yuri N. Sedunov <aris@altlinux.org> 0.60.0-alt1
- 0.60.0

* Mon Nov 25 2019 Yuri N. Sedunov <aris@altlinux.org> 0.58.3-alt1
- 0.58.3

* Fri Oct 11 2019 Yuri N. Sedunov <aris@altlinux.org> 0.58.2-alt1
- 0.58.2

* Mon Oct 07 2019 Yuri N. Sedunov <aris@altlinux.org> 0.58.1-alt1
- 0.58.1

* Mon Sep 09 2019 Yuri N. Sedunov <aris@altlinux.org> 0.58.0-alt1
- 0.58.0

* Tue May 07 2019 Yuri N. Sedunov <aris@altlinux.org> 0.56.3-alt1
- 0.56.3

* Wed Apr 24 2019 Yuri N. Sedunov <aris@altlinux.org> 0.56.2-alt1
- 0.56.2

* Tue Apr 09 2019 Yuri N. Sedunov <aris@altlinux.org> 0.56.1-alt1
- 0.56.1

* Tue Mar 12 2019 Yuri N. Sedunov <aris@altlinux.org> 0.56.0-alt1
- 0.56.0

* Wed Dec 19 2018 Yuri N. Sedunov <aris@altlinux.org> 0.54.3-alt1
- 0.54.3

* Mon Oct 22 2018 Yuri N. Sedunov <aris@altlinux.org> 0.54.2-alt1
- 0.54.2

* Tue Sep 25 2018 Yuri N. Sedunov <aris@altlinux.org> 0.54.1-alt1
- 0.54.1

* Wed Sep 19 2018 Yuri N. Sedunov <aris@altlinux.org> 0.54.0-alt2
- rebuild with atk-2.30.0

* Sun Sep 02 2018 Yuri N. Sedunov <aris@altlinux.org> 0.54.0-alt1
- updated to 0.54.0-9-g8f4e3c19

* Mon May 21 2018 Yuri N. Sedunov <aris@altlinux.org> 0.52.2-alt1
- 0.52.2

* Mon Apr 09 2018 Yuri N. Sedunov <aris@altlinux.org> 0.52.1-alt1
- 0.52.1

* Sun Mar 18 2018 Yuri N. Sedunov <aris@altlinux.org> 0.52.0-alt1.1
- added Url tag

* Tue Mar 13 2018 Yuri N. Sedunov <aris@altlinux.org> 0.52.0-alt1
- 0.52.0

* Tue Oct 31 2017 Yuri N. Sedunov <aris@altlinux.org> 0.50.2-alt1
- 0.50.2

* Mon Oct 02 2017 Yuri N. Sedunov <aris@altlinux.org> 0.50.1-alt1
- 0.50.1

* Mon Sep 11 2017 Yuri N. Sedunov <aris@altlinux.org> 0.50.0-alt1
- 0.50.0

* Wed May 10 2017 Yuri N. Sedunov <aris@altlinux.org> 0.48.3-alt1
- 0.48.3

* Mon Apr 10 2017 Yuri N. Sedunov <aris@altlinux.org> 0.48.2-alt1
- 0.48.2

* Wed Mar 22 2017 Yuri N. Sedunov <aris@altlinux.org> 0.48.1-alt1
- 0.48.1

* Mon Nov 07 2016 Yuri N. Sedunov <aris@altlinux.org> 0.46.1-alt1
- 0.46.1

* Mon Sep 19 2016 Yuri N. Sedunov <aris@altlinux.org> 0.46.0-alt1
- 0.46.0

* Mon May 09 2016 Yuri N. Sedunov <aris@altlinux.org> 0.44.2-alt1
- 0.44.2

* Mon Apr 11 2016 Yuri N. Sedunov <aris@altlinux.org> 0.44.1-alt1
- 0.44.1

* Sat Mar 19 2016 Yuri N. Sedunov <aris@altlinux.org> 0.44.0-alt1
- 0.44.0

* Tue Mar 15 2016 Yuri N. Sedunov <aris@altlinux.org> 0.42.5-alt1
- 0.42.5

* Thu Feb 11 2016 Yuri N. Sedunov <aris@altlinux.org> 0.42.4-alt1
- 0.42.4

* Thu Jan 28 2016 Yuri N. Sedunov <aris@altlinux.org> 0.42.3-alt1
- 0.42.3

* Thu Jan 28 2016 Yuri N. Sedunov <aris@altlinux.org> 0.42.1-alt3
- fised permissions for %%_sysconfdir/profile.d/vte.sh

* Wed Dec 09 2015 Yuri N. Sedunov <aris@altlinux.org> 0.42.1-alt2
- rebuilt against libgnutls.so.30

* Mon Oct 12 2015 Yuri N. Sedunov <aris@altlinux.org> 0.42.1-alt1
- 0.42.1

* Mon Sep 21 2015 Yuri N. Sedunov <aris@altlinux.org> 0.42.0-alt1
- 0.42.0

* Mon May 11 2015 Yuri N. Sedunov <aris@altlinux.org> 0.40.2-alt1
- 0.40.2

* Wed Mar 25 2015 Yuri N. Sedunov <aris@altlinux.org> 0.40.0-alt1
- 0.40.0

* Tue Dec 16 2014 Yuri N. Sedunov <aris@altlinux.org> 0.38.3-alt1
- 0.38.3

* Mon Nov 10 2014 Yuri N. Sedunov <aris@altlinux.org> 0.38.2-alt1
- 0.38.2

* Tue Oct 14 2014 Yuri N. Sedunov <aris@altlinux.org> 0.38.1-alt1
- 0.38.1

* Sun Sep 14 2014 Yuri N. Sedunov <aris@altlinux.org> 0.38.0-alt1
- 0.38.0

* Fri Jun 27 2014 Yuri N. Sedunov <aris@altlinux.org> 0.36.3-alt1
- 0.36.3

* Tue May 13 2014 Yuri N. Sedunov <aris@altlinux.org> 0.36.2-alt1
- 0.36.2

* Sat Apr 26 2014 Yuri N. Sedunov <aris@altlinux.org> 0.36.1-alt1
- 0.36.1

* Mon Mar 24 2014 Yuri N. Sedunov <aris@altlinux.org> 0.36.0-alt1
- 0.36.0

* Tue Mar 18 2014 Yuri N. Sedunov <aris@altlinux.org> 0.35.90-alt1
- 0.35.90

* Tue Oct 15 2013 Yuri N. Sedunov <aris@altlinux.org> 0.34.9-alt1
- 0.34.9

* Tue Sep 17 2013 Yuri N. Sedunov <aris@altlinux.org> 0.34.8-alt1
- 0.34.8

* Sun Jul 07 2013 Yuri N. Sedunov <aris@altlinux.org> 0.34.7-alt1
- 0.34.7

* Mon Jun 10 2013 Yuri N. Sedunov <aris@altlinux.org> 0.34.6-alt1
- 0.34.6

* Mon May 13 2013 Yuri N. Sedunov <aris@altlinux.org> 0.34.5-alt1
- 0.34.5

* Mon Apr 15 2013 Yuri N. Sedunov <aris@altlinux.org> 0.34.4-alt1
- 0.34.4

* Tue Mar 26 2013 Yuri N. Sedunov <aris@altlinux.org> 0.34.3-alt1
- 0.34.3

* Tue Nov 13 2012 Yuri N. Sedunov <aris@altlinux.org> 0.34.2-alt1
- 0.34.2

* Tue Oct 16 2012 Yuri N. Sedunov <aris@altlinux.org> 0.34.1-alt1
- 0.34.1

* Mon Sep 17 2012 Yuri N. Sedunov <aris@altlinux.org> 0.34.0-alt1
- 0.34.0

* Thu Sep 06 2012 Yuri N. Sedunov <aris@altlinux.org> 0.33.90-alt1
- 0.33.90

* Wed May 30 2012 Yuri N. Sedunov <aris@altlinux.org> 0.32.2-alt1
- 0.32.2

* Mon Apr 16 2012 Yuri N. Sedunov <aris@altlinux.org> 0.32.1-alt1
- 0.32.1

* Mon Mar 19 2012 Yuri N. Sedunov <aris@altlinux.org> 0.32.0-alt1
- 0.32.0

* Wed Nov 23 2011 Yuri N. Sedunov <aris@altlinux.org> 0.30.1-alt2
- applied patch proposed in
  http://bugzilla-attachments.gnome.org/attachment.cgi?id=201649
  (ALT #26611)

* Mon Oct 17 2011 Yuri N. Sedunov <aris@altlinux.org> 0.30.1-alt1
- 0.30.1

* Mon Sep 26 2011 Yuri N. Sedunov <aris@altlinux.org> 0.30.0-alt1
- 0.30.0

* Mon Aug 29 2011 Yuri N. Sedunov <aris@altlinux.org> 0.28.2-alt1
- 0.28.2

* Wed Jun 15 2011 Yuri N. Sedunov <aris@altlinux.org> 0.28.1-alt1
- 0.28.1

* Mon Apr 04 2011 Yuri N. Sedunov <aris@altlinux.org> 0.28.0-alt1
- 2.28.0

* Thu Feb 24 2011 Yuri N. Sedunov <aris@altlinux.org> 0.27.90-alt1
- first build for Sisyphus.


