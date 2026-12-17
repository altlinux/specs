%define _unpackaged_files_terminate_build 1

%def_with check

Name: clockenstein
Version: 2.0.9
Release: alt1

Summary: Calendar application for Linux Desktops
License: GPL-3.0-only
Group: Graphical desktop/Other
Url: https://github.com/xapp-project/clockenstein

Source: %name-%version.tar

BuildArch: noarch

BuildRequires(pre): rpm-macros-meson
BuildRequires(pre): rpm-macros-systemd
BuildRequires(pre): rpm-build-python3
BuildRequires(pre): rpm-build-gir

BuildRequires: meson
BuildRequires: cmake
BuildRequires: pkgconfig(gio-2.0)
BuildRequires: /usr/bin/gtk4-update-icon-cache

%filter_from_requires /python3(backends.google)/d
%filter_from_requires /python3(main_window)/d
%filter_from_requires /python3(store)/d

Requires: python3-module-pygobject3
Requires: python3(cairo)
Requires: python3(httplib2)
Requires: python3(google)
Requires: python3(google.oauth2)
Requires: python3(google_auth_httplib2)
Requires: python3(google_auth_oauthlib)
Requires: python3(googleapiclient)
Requires: python3(xapp)
Requires: python3(icalendar)
Requires: python3(setproctitle)
Requires: python3(caldav)
Requires: python3(babel)
Requires: python3(rich)
Requires: python3(pycurl)
Requires: xapp-symbolic-icons

%if_with check
BuildRequires: python3(httplib2)
BuildRequires: python3(google)
BuildRequires: python3(google.oauth2)
BuildRequires: python3(google_auth_httplib2)
BuildRequires: python3(google_auth_oauthlib)
BuildRequires: python3(googleapiclient)
BuildRequires: python3(xapp)
BuildRequires: python3(icalendar)
BuildRequires: python3(setproctitle)
BuildRequires: python3(caldav)
BuildRequires: python3(babel)
BuildRequires: python3(rich)
BuildRequires: python3(pycurl)
BuildRequires: libgsound-gir
BuildRequires: libsecret-gir
%endif

%description
Calendar application for Linux desktops.
Supported Calendars:

* Local calendars.
* Google calendars
* CalDAV calendars (Nextcloud, Memotoo, etc)

Remote calendars are read-only when disconnected or offline.

%prep
%setup
%__subst "s/dist-packages/site-packages/g" test-clocks \
                                           dummy-events.sh \
                                           meson.build \
                                           test-calendar \
                                           debian/clockenstein-daemon.install

%build
%meson
%meson_build

%install
%meson_install

%find_lang %name

%check
export LC_ALL=C
%meson_test

%files -f %{name}.lang
%doc README.md
%_sysconfdir/xdg/autostart/clockenstein-daemon.desktop
%_sysconfdir/xdg/autostart/clockenstein-notification-agent.desktop
%_bindir/clockenstein-calendar
%_bindir/clockenstein-cli
%_bindir/clockenstein-clocks
%_bindir/clockenstein-daemon
%_bindir/clockenstein-notification-agent
%python3_sitelibdir_noarch/clockenstein
%_userunitdir/clockenstein-daemon.service
%_userunitdir/clockenstein-notification-agent.service
%_desktopdir/org.x.clockenstein.Calendar.desktop
%_desktopdir/org.x.clockenstein.Clocks.desktop
%dir %_datadir/clockenstein
%dir %_datadir/clockenstein/agent
%_datadir/clockenstein/agent/agent.py
%dir %_datadir/clockenstein/calendar
%_datadir/clockenstein/calendar/calendar_app.py
%_datadir/clockenstein/calendar/dbus.py
%_datadir/clockenstein/calendar/event_dialog.py
%_datadir/clockenstein/calendar/main_window.py
%_datadir/clockenstein/calendar/preferences.py
%_datadir/clockenstein/calendar/store.py
%_datadir/clockenstein/calendar/style.css
%dir %_datadir/clockenstein/calendar/backends
%_datadir/clockenstein/calendar/backends/caldav.py
%_datadir/clockenstein/calendar/backends/google.py
%_datadir/clockenstein/calendar/backends/remote.py
%dir %_datadir/clockenstein/calendar/views
%_datadir/clockenstein/calendar/views/__init__.py
%_datadir/clockenstein/calendar/views/colors.py
%_datadir/clockenstein/calendar/views/day_view.py
%_datadir/clockenstein/calendar/views/month_view.py
%_datadir/clockenstein/calendar/views/week_view.py
%dir %_datadir/clockenstein/calendar/widgets
%_datadir/clockenstein/calendar/widgets/mini_calendar.py
%dir %_datadir/clockenstein/clocks
%_datadir/clockenstein/clocks/clocks_app.py
%_datadir/clockenstein/clocks/style.css
%dir %_datadir/clockenstein/daemon
%_datadir/clockenstein/daemon/daemon.py
%dir %_datadir/clockenstein/sounds
%_datadir/clockenstein/sounds/notification.oga
%_datadir/dbus-1/services/org.x.clockenstein.Calendar.Service.service
%_datadir/glib-2.0/schemas/org.x.clockenstein.gschema.xml
%_iconsdir/hicolor/scalable/apps/clockenstein-calendar.svg
%_iconsdir/hicolor/scalable/apps/clockenstein-clocks.svg
%_datadir/metainfo/org.x.clockenstein.Calendar.metainfo.xml
%_datadir/metainfo/org.x.clockenstein.Clocks.metainfo.xml

%changelog
* Thu Dec 17 2026 Nikolay Strelkov <snk@altlinux.org> 2.0.9-alt1
- New version 2.0.9.

* Sat Dec 12 2026 Nikolay Strelkov <snk@altlinux.org> 2.0.8-alt1
- New version 2.0.8.

* Sat Dec 05 2026 Nikolay Strelkov <snk@altlinux.org> 2.0.7-alt1
- New version 2.0.7.

* Thu Dec 03 2026 Nikolay Strelkov <snk@altlinux.org> 2.0.6-alt1
- New version 2.0.6.

* Wed Nov 25 2026 Nikolay Strelkov <snk@altlinux.org> 2.0.5-alt1
- New version 2.0.5.

* Wed Nov 18 2026 Nikolay Strelkov <snk@altlinux.org> 2.0.4-alt1
- New version 2.0.4.

* Sat Nov 14 2026 Nikolay Strelkov <snk@altlinux.org> 2.0.3-alt1
- New version 2.0.3.

* Sun Nov 01 2026 Nikolay Strelkov <snk@altlinux.org> 2.0.2-alt2
- Spec refined.

* Wed Oct 14 2026 Nikolay Strelkov <snk@altlinux.org> 2.0.2-alt1
- New version 2.0.2.

* Fri Oct 09 2026 Nikolay Strelkov <snk@altlinux.org> 2.0.1-alt1
- New version 2.0.1.

* Fri Sep 18 2026 Nikolay Strelkov <snk@altlinux.org> 2.0.0-alt1
- New version 2.0.0.

* Fri Sep 11 2026 Nikolay Strelkov <snk@altlinux.org> 1.0.0-alt1
- Initial build for Sisyphus
