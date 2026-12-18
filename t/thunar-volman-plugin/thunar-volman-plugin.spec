%define base thunar-volman
Name: %base-plugin
Version: 4.21.0
Release: alt1

Summary: Thunar volume manager plugin
Summary (ru): Дополнение Thunar для управления подключенными устройствами
License: GPLv2+
Group: Graphical desktop/XFce
Url: https://docs.xfce.org/xfce/thunar/thunar-volman
Packager: XFCE Team <xfce@packages.altlinux.org>

Vcs: https://gitlab.xfce.org/xfce/thunar-volman.git
Source: %base-%version.tar
Patch: %base-%version-%release.patch

BuildRequires(pre): rpm-build-xfce4 xfce4-dev-tools
BuildRequires(pre): meson rpm-macros-meson >= 1.3.1-alt1
BuildRequires: libxfconf-devel libxfce4ui-gtk3-devel >= 4.21.8 libxfce4util-devel
BuildRequires: libgtk+3-devel libgudev-devel libnotify-devel

Requires: gvfs

%define _unpackaged_files_terminate_build 1

%description
thunar-volman is an extension for the Thunar File Manager, which enables
automatic management of removable drives and media. For example, if
thunar-volman is installed and configured properly, and you plug in your
digitcal camera, it will automatically spawn your preferred photo
application and import the new pictures from your camera.

%description -l ru
Данный пакет содержит в себе дополнение для файлового менеджера Thunar
позволяющее управлять подключенными к системе съемными устройствами.
Например, если данное дополнение установлено и настроено и вы подключите
цифровую камеру, автоматически запустится указанное вами приложение для
получения фотографий с камеры и работы с ними.

%prep
%setup -n %base-%version
%patch -p1

%build
%meson \
	-Dnotifications=enabled

%meson_build -v

%install
%meson_install
%find_lang %base

%files -f %base.lang
%doc README.md AUTHORS NEWS
%_bindir/*
%_iconsdir/hicolor/*/*/*
%_desktopdir/*.desktop

%changelog
* Fri Dec 18 2026 Mikhail Efremov <sem@altlinux.org> 4.21.0-alt1
- Switched to meson build.
- Updated to 4.21.0.

* Sun Oct 18 2026 Ajrat Makhmutov <rauty@altlinux.org> 4.20.0-alt2
- Pass the disc to the default video disc player (Closes: 60822).

* Mon Dec 16 2024 Mikhail Efremov <sem@altlinux.org> 4.20.0-alt1
- Updated to 4.20.0.

* Mon Dec 02 2024 Mikhail Efremov <sem@altlinux.org> 4.19.1-alt1
- Updated to 4.19.1.

* Fri Nov 01 2024 Mikhail Efremov <sem@altlinux.org> 4.19.0-alt1
- Updated to 4.19.0.

* Fri Dec 16 2022 Mikhail Efremov <sem@altlinux.org> 4.18.0-alt1
- Packaged NEWS file.
- Updated description.
- Updated to 4.18.0.

* Thu Dec 01 2022 Mikhail Efremov <sem@altlinux.org> 4.17.1-alt1
- Updated to 4.17.1.

* Wed Nov 02 2022 Mikhail Efremov <sem@altlinux.org> 4.17.0-alt1
- Updated to 4.17.0.

* Wed Dec 23 2020 Mikhail Efremov <sem@altlinux.org> 4.16.0-alt1
- Updated to 4.16.0.

* Mon Nov 02 2020 Mikhail Efremov <sem@altlinux.org> 4.15.1-alt1
- Updated to 4.15.1.

* Thu Sep 03 2020 Mikhail Efremov <sem@altlinux.org> 4.15.0-alt1
- Added Vcs tag.
- Updated Url tag.
- Don't use rpm-build-licenses.
- Updated to 4.15.0.

* Mon Aug 12 2019 Mikhail Efremov <sem@altlinux.org> 0.9.5-alt1
- Updated to 0.9.5.

* Mon Jul 29 2019 Mikhail Efremov <sem@altlinux.org> 0.9.4-alt1
- Updated to 0.9.4.

* Sun Jun 30 2019 Mikhail Efremov <sem@altlinux.org> 0.9.3-alt1
- Updated to 0.9.3.

* Tue May 21 2019 Mikhail Efremov <sem@altlinux.org> 0.9.2-alt1
- Updated to 0.9.2.

* Tue Nov 27 2018 Mikhail Efremov <sem@altlinux.org> 0.9.1-alt1
- Updated to 0.9.1.

* Thu Aug 09 2018 Mikhail Efremov <sem@altlinux.org> 0.9.0-alt1
- Enable debug (minimum level).
- Update url.
- Use _unpackaged_files_terminate_build.
- Updated to 0.9.0.

* Fri Mar 06 2015 Mikhail Efremov <sem@altlinux.org> 0.8.1-alt1
= Drop obsoleted patch.
- Updated to 0.8.1.

* Tue May 21 2013 Mikhail Efremov <sem@altlinux.org> 0.8.0-alt2
- Use xfce_dialog_show_help ().

* Sun Apr 29 2012 Mikhail Efremov <sem@altlinux.org> 0.8.0-alt1
- Updated to 0.8.0.

* Tue Apr 17 2012 Mikhail Efremov <sem@altlinux.org> 0.7.1-alt1
- Updated to 0.7.1.

* Mon Apr 09 2012 Mikhail Efremov <sem@altlinux.org> 0.7.0-alt1
- Updated to 0.7.0.

* Wed Nov 30 2011 Mikhail Efremov <sem@altlinux.org> 0.6.0-alt4
- Run xfce4-fixkeyboard script when USB keyboard is plugged.

* Wed Aug 31 2011 Mikhail Efremov <sem@altlinux.org> 0.6.0-alt3
- Add gvfs to requires (closes: #26190).

* Mon Jul 18 2011 Mikhail Efremov <sem@altlinux.org> 0.6.0-alt2
- Fix ThunarHelp path.

* Wed Jan 26 2011 Mikhail Efremov <sem@altlinux.org> 0.6.0-alt1
- Spec cleanup, tar.bz2 -> tar.
- Updated to 0.6.0.

* Tue May 12 2009 Denis Koryavov <dkoryavov@altlinux.org> 0.3.80+svn7321-alt1
- Added russian translation

* Mon Dec 29 2008 Eugene Ostapets <eostapets@altlinux.ru> 0.3.80-alt1
- new version

* Tue Jan 30 2007 Eugene Ostapets <eostapets@altlinux.ru> 0.1.2-alt1
- First build

