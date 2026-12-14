%define _unpackaged_files_terminate_build 1
%define _libexecdir %_prefix/libexec

%def_with check

Name: ayatana-indicator-datetime
Version: 26.6.0
Release: alt2

Summary: Ayatana Indicator providing clock and calendar
License: GPLv3
Group: Graphical desktop/Other
Url: https://github.com/AyatanaIndicators/ayatana-indicator-datetime

Source: %name-%version.tar

# sync with version 26.6.0-2.1 from Debian unstable
Patch: %name-%version-%release.patch

ExcludeArch: ppc64le

BuildRequires(pre): rpm-macros-cmake
BuildRequires(pre): rpm-macros-systemd

BuildRequires: cmake
BuildRequires: gcc-c++
BuildRequires: pkgconfig(libayatana-common)
BuildRequires: pkgconfig(gstreamer-1.0)
BuildRequires: pkgconfig(libnotify)
BuildRequires: pkgconfig(properties-cpp)
BuildRequires: pkgconfig(libaccounts-glib)
BuildRequires: pkgconfig(messaging-menu)
BuildRequires: pkgconfig(uuid)
BuildRequires: pkgconfig(libecal-2.0)
BuildRequires: ayatana-cmake-modules
BuildRequires: pkgconfig(libsystemd)
BuildRequires: intltool

# for Lomiri
BuildRequires: pkgconfig(lomiri-url-dispatcher)
BuildRequires: pkgconfig(lomiri-sounds)
BuildRequires: pkgconfig(lomiri-schemas)
BuildRequires: extra-cmake-modules

%if_with check
BuildRequires: pkgconfig(dbustest-1)
BuildRequires: pkgconfig(gtest)
BuildRequires: ctest
BuildRequires: python3(dbusmock)
BuildRequires: dbus-test-runner
BuildRequires: evolution-data-server
BuildRequires: tzdata
BuildRequires: tzdata-zonetab-legacy
%endif

Requires: ayatana-indicator-datetime-common

%description
This Ayatana Indicator provides a combined calendar, clock, alarm
and event management tool.

%package -n ayatana-indicator-datetime-common
Summary: Common files used by both Ayatana/Lomiri Indicator Datetime variants
Group: Graphical desktop/Other
BuildArch: noarch

%description -n ayatana-indicator-datetime-common
Ayatana / Lomiri Indicator Datetime are two variants of the Ayatana
Datetime Indicator built for different use cases. They provide a
combined calendar, clock, alarm and event management tool for common
desktop environments and for the Lomiri operating environment.

This package contains files used by both variants.

%package -n lomiri-indicator-datetime
Summary: Lomiri Indicator providing clock and calendar
Group: Graphical desktop/Other
Requires: ayatana-indicator-datetime-common

%description -n lomiri-indicator-datetime
This Lomiri Indicator provides a combined calendar, clock, alarm and
event management tool.

This variant of the datetime indicator is targeted for being used on
Lomiri, this indicator supports phone devices.

This variant of the datetime indicator has been built for using
msyncd (mkcal) as ICS data storage backend.

%prep
%setup
%patch -p1

%build
%cmake -B build_a \
%if_with check
       -DENABLE_TESTS=ON \
%else
       -DENABLE_TESTS=OFF \
%endif
       -DENABLE_LOMIRI_FEATURES=OFF
cmake --build "build_a" -j%__nprocs

%cmake -B build_l \
%if_with check
       -DENABLE_TESTS=ON \
%else
       -DENABLE_TESTS=OFF \
%endif
       -DENABLE_LOMIRI_FEATURES=ON
cmake --build "build_l" -j%__nprocs

%install
export DESTDIR="%buildroot"
cmake --install "build_a" --verbose
cmake --install "build_l" --verbose

find %buildroot -type f -name "*.la" -delete -print

# these translations are ignored by %%find_lang
rm -fv %buildroot%_datadir/locale/it_CARES/LC_MESSAGES/%name.mo
rm -fv %buildroot%_datadir/locale/zh_LATN@pinyin/LC_MESSAGES/%name.mo

%find_lang %name

%check
%ifarch %ix86
%ctest --test-dir "build_a" -E "test-eds-ics-repeating-events|test-eds-ics-nonrepeating-events|test-eds-ics-missing-trigger"
%ctest --test-dir "build_l" -E "test-eds-ics-repeating-events|test-eds-ics-nonrepeating-events|test-eds-ics-missing-trigger"
%else
%ctest --test-dir "build_a"
%ctest --test-dir "build_l"
%endif

%files
%config %_sysconfdir/xdg/autostart/%name.desktop
%_userunitdir/%name.service
%dir %_libexecdir/%name/
%_libexecdir/%name/%{name}-service

%files -n ayatana-indicator-datetime-common -f %name.lang
%doc COPYING AUTHORS INSTALL.md NEWS NEWS.Canonical README.md
%_datadir/glib-2.0/schemas/org.ayatana.indicator.datetime.gschema.xml
%_datadir/ayatana/indicators/org.ayatana.indicator.datetime

%files -n lomiri-indicator-datetime
%dir %_libexecdir/lomiri-indicator-datetime
%_libexecdir/lomiri-indicator-datetime/lomiri-indicator-datetime-service
%_userunitdir/lomiri-indicator-datetime.service

%changelog
* Mon Dec 14 2026 Nikolay Strelkov <snk@altlinux.org> 26.6.0-alt2
- Spec refined.
- Enabled tests.
- Rebuild with libical 4.0 (closes: #61906), thanks to lav@.

* Fri Jun 12 2026 Nikolay Strelkov <snk@altlinux.org> 26.6.0-alt1
- New version 26.6.0.

* Sun Jul 20 2025 Nikolay Strelkov <snk@altlinux.org> 25.4.0-alt2
- Enable Lomiri support.

* Sat Apr 12 2025 Nikolay Strelkov <snk@altlinux.org> 25.4.0-alt1
- New version 25.4.0.

* Sat Mar 22 2025 Nikolay Strelkov <snk@altlinux.org> 24.5.1-alt1
- New version 24.5.1.

* Sat Nov 23 2024 Nikolay Strelkov <snk@altlinux.org> 24.5.0-alt1
- New version 24.5.0.

* Sun Jan 28 2024 Nikolay Strelkov <snk@altlinux.org> 22.9.0-alt3
- Handle review issues:
  + removed obsolete Packager tag
  + break BuildRequires to multiple lines
  + break BuildRequires(pre) to multiple lines
  + do not own systemd dirs (thanks to @antohami)
  + do not own /usr/share/ayatana/indicators
  + temporary disable build on ppc64le

* Wed Aug 09 2023 Nikolay Strelkov <snk@altlinux.org> 22.9.0-alt2
- Removed translations which are ignored by %%find_lang
- Language specific files are declared
- Move service to /usr/libexec for compatibility with MATE Tweak and Debian

* Sun Nov 06 2022 Nikolay Strelkov <snk@altlinux.org> 22.9.0-alt1
- Initial build for Sisyphus
