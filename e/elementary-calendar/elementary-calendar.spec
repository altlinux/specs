%define _unpackaged_files_terminate_build 1
%define _stripped_files_terminate_build 1

%define appname io.elementary.calendar

%ifarch %ix86
%def_without check
%else
%def_with check
%endif

Name: elementary-calendar
Version: 9.0.0
Release: alt1

Summary: Desktop calendar app designed for elementary OS
License: GPL-3.0-or-later
Group: Graphical desktop/Other
Url: https://github.com/elementary/calendar

Source: %name-%version.tar

Patch: %name-%version-%release.patch

BuildRequires(pre): rpm-macros-meson
BuildRequires(pre): rpm-macros-cmake
BuildRequires(pre): rpm-build-vala

BuildRequires: meson
BuildRequires: cmake
BuildRequires: vala-tools
BuildRequires: pkgconfig(libadwaita-1)
BuildRequires: pkgconfig(gee-0.8)
BuildRequires: pkgconfig(granite-7)
BuildRequires: pkgconfig(libedataserver-1.2)
BuildRequires: pkgconfig(geocode-glib-2.0)
BuildRequires: pkgconfig(folks)
BuildRequires: pkgconfig(libgeoclue-2.0)
BuildRequires: pkgconfig(libportal)
BuildRequires: pkgconfig(libportal-gtk4)
BuildRequires: pkgconfig(shumate-1.0)
BuildRequires: vapi(libedataserverui-1.2)
BuildRequires: vapi(folks)

%if_with check
BuildRequires: tzdata
BuildRequires: tzdata-zonetab-legacy
%endif

Requires: lib%{name} = %{version}-%{release}

%description
A slim, lightweight calendar app that syncs and manages multiple calendars
in one place.

It features an easy to use yet powerful user interface, provides a daemon
to notify the user about upcoming events and supports synchronization with
most online services.

%package -n lib%{name}
Summary: Library for %name
Group: System/Libraries

%description -n lib%name
%summary

This package contains the shared library used for %name.

%package -n lib%{name}-devel
Summary: Development files for %name
Group: Development/Other

Requires: lib%{name} = %{version}-%{release}

%description -n lib%{name}-devel
%summary

This package contains the development files used for %name.

%prep
%setup
%patch -p1

%build
%meson
%meson_build

%install
%meson_install

%find_lang %appname

%check
%meson_test

%files -f %{appname}.lang
%doc COPYING README.md
%_bindir/%appname
%_desktopdir/%{appname}.desktop
%_iconsdir/hicolor/*/apps/%{appname}.svg
%_iconsdir/hicolor/*/actions/%{appname}*.svg
%_datadir/glib-2.0/schemas/%{appname}.gschema.xml
%_datadir/metainfo/%{appname}.metainfo.xml
%_libdir/io.elementary.calendar/plugins/CalDAV/libcaldav.so
%_libdir/io.elementary.calendar/plugins/Google/libgoogle.so
%_libdir/io.elementary.calendar/plugins/Web/libweb.so

%exclude %_datadir/locale/zh_Hant/LC_MESSAGES/io.elementary.calendar.mo

%files -n lib%{name}
%_libdir/libelementary-calendar.so.0
%_libdir/libelementary-calendar.so.0.1

%files -n lib%{name}-devel
%_libdir/libelementary-calendar.so
%dir %_includedir/elementary-calendar
%_includedir/elementary-calendar/elementary-calendar.h
%_pkgconfigdir/elementary-calendar.pc
%exclude %_vapidir/elementary-calendar.deps
%exclude %_vapidir/elementary-calendar.vapi

%changelog
* Thu Dec 17 2026 Nikolay Strelkov <snk@altlinux.org> 9.0.0-alt1
- New version 9.0.0.

* Sat Dec 12 2026 Nikolay Strelkov <snk@altlinux.org> 8.0.2-alt2
- Fixed FTBFS.

* Sun Aug 16 2026 Nikolay Strelkov <snk@altlinux.org> 8.0.2-alt1
- New version 8.0.2.

* Tue Nov 18 2025 Nikolay Strelkov <snk@altlinux.org> 8.0.1-alt1
- New version 8.0.1.

* Sat Sep 20 2025 Nikolay Strelkov <snk@altlinux.org> 8.0.0-alt1
- Initial build for Sisyphus

