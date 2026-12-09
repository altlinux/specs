%define _unpackaged_files_terminate_build 1

Name: veyon
Version: 4.11.6
Release: alt1

Summary: Open source computer monitoring and classroom management
Summary(ru.UTF-8): Программа с открытым кодом для контроля компьютеров и организации учебного процесса
License: GPLv2
Group: Education
Url: https://veyon.io/
VCS: https://github.com/veyon/veyon/

Source0: %name-%version.tar
Source1: %name-%version-3rdparty-kldap.tar
Source2: %name-%version-3rdparty-qthttpserver.tar
Source3: %name-%version-3rdparty-qthttpserver-src-3rdparty-http-parser.tar
Source4: %name-%version-3rdparty-x11vnc.tar

Patch1: alt-veyon-libdir.patch
Patch2: alt-desktop-russian-translation.patch
Patch3: alt-policy-russian-translation.patch
Patch4: 0001-veyon-fix-shutdown-reboot-4.11.5.patch
Patch5: 0002-veyon-desktop-workflows-qml-4.11.5.patch
Patch6: 0003-veyon-demo-context-menu-recipients-4.11.5.patch
Patch7: 0004-veyon-parent-file-dialogs-4.11.6.patch

Requires: polkit qca-qt6-ossl qt6-translations
Obsoletes: italc3

BuildRequires(pre): rpm-macros-cmake
BuildRequires: rpm-build-kf6
BuildRequires: gcc-c++ make cmake
BuildRequires: qt6-base-devel
BuildRequires: qt6-tools-devel
BuildRequires: qt6-5compat-devel
BuildRequires: qt6-httpserver-devel
BuildRequires: qt6-declarative-devel
BuildRequires: libjpeg-devel
BuildRequires: zlib-devel
BuildRequires: liblzo2-devel
BuildRequires: libssl-devel
BuildRequires: libldap-devel
BuildRequires: libpam0-devel
BuildRequires: libsasl2-devel
BuildRequires: libpng-devel
BuildRequires: libXrandr-devel
BuildRequires: libXinerama-devel
BuildRequires: libqca-qt6-devel
BuildRequires: libXdamage-devel
BuildRequires: libXtst-devel
BuildRequires: libfakekey-devel
BuildRequires: libXcomposite-devel
BuildRequires: libXcursor-devel
BuildRequires: libproc2-devel
BuildRequires: libvncserver-devel
BuildRequires: libXi-devel
BuildRequires: pipewire-libs-devel
BuildRequires: libwayland-client-devel
BuildRequires: wayland-protocols
BuildRequires: wayland-devel

%description
Veyon is a free and open source software
for computer monitoring and classroom management supporting Windows and Linux.
It enables teachers to view and control computer labs and interact with students.
Veyon is available in different languages and provides lots of useful features:

* see what's going on in computer labs in overview mode and take screenshots
* remote control computers to support and help users
* broadcast teacher's screen to students in realtime by using demo mode
(either in fullscreen or in a window)
* lock workstations for attracting attention to teacher
* send text messages to students
* powering on/off and rebooting computers remote
* remote logoff and remote execution of arbitrary commands/scripts
* home schooling - Veyon's network technology is not restricted to a subnet
and therefore students at home can join lessons via VPN connections
just by installing the Veyon service.

%description -l ru_RU.UTF-8
Veyon - это бесплатное программное обеспечение с открытым исходным кодом
для контроля компьютеров и организации учебного процесса, поддерживающее Windows и Linux.
Оно позволяет учителям просматривать и контролировать компьютерные классы
и взаимодействовать со студентами.
Veyon доступен на разных языках и предоставляет множество полезных функций:

* просмотр происходящего в компьютерных классах в режиме обзора и создание скриншотов
* удаленное управление компьютерами для поддержки и помощи пользователям
* трансляция экрана учителя ученикам в режиме реального времени,
используя демонстрационный режим (либо в полноэкранном режиме, либо в окне)
* блокировка рабочих мест для привлечения внимания к учителю
* отправка текстовых сообщений студентам
* удалённое включение / выключение и перезагрузка компьютеров
* удаленный выход из системы и удаленное выполнение произвольных команд / скриптов
* домашнее обучение - сетевые технологии Veyon не ограничиваются подсетью,
поэтому студенты могут присоединиться к урокам через VPN-подключения,
просто установив Veyon у себя на домашнем ПК.

%prep
%setup -a1 -a2 -a3 -a4
%autopatch -p1

# Fix: error: "_FORTIFY_SOURCE" redefined [-Werror]
# _FORTIFY_SOURCE enabled by default
sed -i -e '/-D_FORTIFY_SOURCE=2/d' CMakeLists.txt

%ifarch %e2k
sed -i "s/-Werror/-Wno-error/" cmake/modules/SetDefaultTargetProperties.cmake
# workaround of SIGILL in ecf_opt64 from LCC 1.25.23
sed -i "s/QOverload<int>::of(&QComboBox::/(void(QComboBox::*)(int))(\&QComboBox::/" \
	core/src/Configuration/UiMapping.h
%endif

%build
%cmake \
%ifarch %e2k
	-DWITH_LTO=OFF \
%endif
	-DSYSTEMD_SERVICE_INSTALL_DIR:PATH=%_unitdir \
%if %__gcc_version >= 16
	-DCMAKE_CXX_FLAGS="-Wno-error=sfinae-incomplete"\
%endif
	%nil
%cmake_build

%install
%cmakeinstall_std

%post
if [ $DISPLAY != "" ]; then
    flatpak permission-set kde-authorized screencast io.veyon.veyon-server yes
    flatpak permission-set kde-authorized remote-desktop io.veyon.veyon-server yes
fi

%files
%doc COPYING README.md
%_libdir/*.so
%_libdir/veyon/
%_bindir/veyon-*
%_unitdir/veyon.service
%_datadir/veyon/
%_datadir/pixmaps/veyon-*.xpm
%_datadir/polkit-1/actions/io.veyon.veyon-*.policy
%_iconsdir/hicolor/*/apps/veyon-*
%_desktopdir/veyon-*.desktop
%_desktopdir/io.veyon.veyon-server.desktop
%_datadir/dbus-1/services/io.veyon.veyon-server.service
%_unitdir/veyon-auth-helper.service
%_datadir/dbus-1/system-services/io.veyon.AuthHelper.service
%_datadir/dbus-1/system.d/io.veyon.AuthHelper.conf
%_datadir/dbus-1/system.d/io.veyon.veyon-service.conf
%_unitdir/veyon-login-helper.service
%_datadir/dbus-1/system-services/io.veyon.LoginHelper.service
%_datadir/dbus-1/system.d/io.veyon.LoginHelper.conf
%_datadir/lightdm/lightdm.conf.d/90-veyon-login.conf

%changelog
* Wed Dec 09 2026 Ilya Muhamadeev <nicourced@altlinux.org> 4.11.6-alt1
- New version.
- Fix redisign:
  + Add text field enlargement on cut lines (Closes: 61820).
  + Remove empty spaces in menu (Closes: 61822).
  + Fix keys import and export (Closes: 61819).

* Mon Nov 23 2026 Ilya Muhamadeev <nicourced@altlinux.org> 4.11.5-alt1
- New version.
- New UI by rauty.
- Use new plasma calls for remote shutdoen and reboot (Closes: 61260).
- Add new service and greeter wrapper for remote login and remote greeter
  session control (Closes: 39892).
- Use the filtered classroom computer list as the recipient set when sharing a
  selected user screen (Closes: 61354).

* Tue Nov 11 2026 Ilya Muhamadeev <nicourced@altlinux.org> 4.11.4-alt3
- Fix FTBFS, turn off SFINAE incomplete error (when function is auto and is
  found to be incomplete but then is being used as a complete function).

* Tue Nov 03 2026 Ilya Muhamadeev <nicourced@altlinux.org> 4.11.4-alt2
- Return desktop and polkit russian translations (Closes: 61045).

* Tue Oct 20 2026 Ilya Muhamadeev <nicourced@altlinux.org> 4.11.4-alt1
- New version (Closes: 60478).

* Tue Jul 21 2026 Ilya Muhamadeev <nicourced@altlinux.org> 4.11.2-alt1
- New version.

* Tue Jul 21 2026 Ilya Muhamadeev <nicourced@altlinux.org> 4.11.0-alt3
- Fix add computer button disabling (Closes: 37952).

* Thu Jul 16 2026 Ilya Muhamadeev <nicourced@altlinux.org> 4.11.0-alt2
- Fix location table reset (closes: 37952).

* Tue Jul 14 2026 Ilya Muhamadeev <nicourced@altlinux.org> 4.11.0-alt1
- New version.

* Thu Jun 04 2026 Ilya Muhamadeev <nicourced@altlinux.org> 4.10.4-alt1
- New version.
- Exclude the local host from the screen lock broadcast so the master keeps
  control, mirroring the demo client behaviour.

* Sat May 23 2026 Ajrat Makhmutov <rauty@altlinux.org> 4.10.3-alt1
- New version.

* Sat May 23 2026 Ajrat Makhmutov <rauty@altlinux.org> 4.10.2-alt6
- Demo: don't lock the master computer when
  sharing a user screen fullscreen (Closes: 41102).

* Fri May 22 2026 Ajrat Makhmutov <rauty@altlinux.org> 4.10.2-alt5
- Enable the WebAPI plugin (Closes: 56194).
- Configurator: hide x11vnc parameters label in standard view (Closes: 52928).

* Fri May 22 2026 Ajrat Makhmutov <rauty@altlinux.org> 4.10.2-alt4
- Configurator: auto-increment default names for new objects (Closes: 41420).

* Thu May 21 2026 Ajrat Makhmutov <rauty@altlinux.org> 4.10.2-alt3
- List FreeIPA in the distinguished-name
  group member option (Closes: 51651).

* Sun Mar 29 2026 Ilya Muhamadeev <nicourced@altlinux.org> 4.10.2-alt2
- Update translation.

* Sun Mar 29 2026 Ilya Muhamadeev <nicourced@altlinux.org> 4.10.2-alt1
- New version.

* Mon Mar 16 2026 Ilya Muhamadeev <nicourced@altlinux.org> 4.10.1-alt1
- New version.

* Mon Jan 26 2026 Ilya Muhamadeev <nicourced@altlinux.org> 4.10.0-alt1
- New version.

* Fri Aug 15 2025 Ilya Muhamadeev <nicourced@altlinux.org> 4.9.7-alt1
- New version.

* Sun Jun 01 2025 Ajrat Makhmutov <rauty@altlinux.org> 4.9.6-alt1
- New version.

* Fri Apr 11 2025 Ajrat Makhmutov <rauty@altlinux.org> 4.9.5-alt1
- New version.

* Mon Mar 24 2025 Ajrat Makhmutov <rauty@altlinux.org> 4.9.4-alt1
- New version.

* Mon Feb 17 2025 Ajrat Makhmutov <rauty@altlinux.org> 4.9.3-alt1
- New version.

* Sat Feb 01 2025 Ajrat Makhmutov <rauty@altlinux.org> 4.9.2-alt2
- Fix the Russian translation of the character '&&' (logical AND).

* Thu Jan 30 2025 Ajrat Makhmutov <rauty@altlinux.org> 4.9.2-alt1
- New version.

* Wed Dec 04 2024 Ajrat Makhmutov <rauty@altlinux.org> 4.9.1-alt1
- New version.
- Configurator: add Russian translation to PolicyKit file.

* Mon Oct 07 2024 Ajrat Makhmutov <rauty@altlinux.org> 4.9.0-alt2
- Change the runtime requirements from Qt5 to Qt6 (closes: 51649).

* Sat Sep 21 2024 Ajrat Makhmutov <rauty@altlinux.org> 4.9.0-alt1
- New version.
- Change the build requirements from Qt5 to Qt6.

* Thu Jun 27 2024 Ajrat Makhmutov <rauty@altlinux.org> 4.8.3-alt3
- fix FTBFS: specify the new path to the systemd services

* Mon Mar 18 2024 Ajrat Makhmutov <rauty@altlinux.org> 4.8.3-alt2
- use libprocps instead libproc2 for branches less than p11

* Thu Mar 07 2024 Ajrat Makhmutov <rauty@altlinux.org> 4.8.3-alt1
- new version 4.8.3

* Thu Oct 12 2023 Egor Ignatov <egori@altlinux.org> 4.8.2-alt2
- update BuildRequires

* Tue Oct 03 2023 Egor Ignatov <egori@altlinux.org> 4.8.2-alt1
- new version 4.8.2 (closes: #47470)

* Fri Apr 28 2023 Egor Ignatov <egori@altlinux.org> 4.8.0-alt1
- new version 4.8.0

* Mon Sep 05 2022 Ilya Kurdyukov <ilyakurdyukov@altlinux.org> 4.7.4-alt2.1
- fixed build for Elbrus

* Tue Aug 09 2022 Egor Ignatov <egori@altlinux.org> 4.7.4-alt2
- fix Screen Lock and Fullscreen Demo

* Fri Jul 29 2022 Egor Ignatov <egori@altlinux.org> 4.7.4-alt1
- new version 4.7.4

* Tue Jul 19 2022 Egor Ignatov <egori@altlinux.org> 4.7.3-alt4
- cherry-pick commits from alt-fix-builtindirectory-computers-list-display patch

* Tue Jul 19 2022 Egor Ignatov <egori@altlinux.org> 4.7.3-alt3
- Use update-submodules.sh

* Mon Jul 18 2022 Egor Ignatov <egori@altlinux.org> 4.7.3-alt2
- Backport KDE open website workaround (closes: #41101)

* Fri Jun 03 2022 Egor Ignatov <egori@altlinux.org> 4.7.3-alt1
- new version 4.7.3
- 9e4b294d9 linux: runProgramAsUser set gid as well

* Thu Jun 02 2022 Egor Ignatov <egori@altlinux.org> 4.7.2-alt2
- backport upstream commit to fix build with gcc12

* Fri May 06 2022 Ilya Kurdyukov <ilyakurdyukov@altlinux.org> 4.7.2-alt1.1
- fixed build for Elbrus

* Thu Mar 17 2022 Egor Ignatov <egori@altlinux.org> 4.7.2-alt1
- new version

* Tue Dec 28 2021 Egor Ignatov <egori@altlinux.org> 4.7.0-alt1
- new version

* Wed Nov 10 2021 Egor Ignatov <egori@altlinux.org> 4.6.0-alt4
- Build with downstream commits

* Wed Nov 10 2021 Egor Ignatov <egori@altlinux.org> 4.6.0-alt3
- Complete Russian translation (thanks Olesya Gerasimenko) (closes: #41183)

* Wed Oct 13 2021 Ilya Kurdyukov <ilyakurdyukov@altlinux.org> 4.6.0-alt2
- fixed build for Elbrus

* Mon Sep 27 2021 Egor Ignatov <egori@altlinux.org> 4.6.0-alt1
- new version

* Fri Aug 20 2021 Egor Ignatov <egori@altlinux.org> 4.5.7-alt1
- new version

* Tue Jun 29 2021 Egor Ignatov <egori@altlinux.org> 4.5.6-alt2
- update build dependencies

* Wed Jun 02 2021 Egor Ignatov <egori@altlinux.org> 4.5.6-alt1
- new version

* Thu May 13 2021 Egor Ignatov <egori@altlinux.org> 4.5.5-alt2
- fix login with sddm and lightdm (Closes: #39892)

* Tue Apr 27 2021 Egor Ignatov <egori@altlinux.org> 4.5.5-alt1
- new version
- Import fix to #37952 as a patch

* Sat Apr 10 2021 Egor Ignatov <egori@altlinux.org> 4.5.4-alt3
- Clean up spec

* Wed Mar 24 2021 Egor Ignatov <egori@altlinux.org> 4.5.4-alt2
- Fixed:
  + ALT Education authentification error (#37960)
  + Incorrect display of the Computers list (#37952)
  + Typo in russian translation

* Wed Mar 17 2021 Egor Ignatov <egori@altlinux.org> 4.5.4-alt1
- new version

* Thu Mar 11 2021 Sergey V Turchin <zerg@altlinux.org> 4.4.2-alt2
- merge p9 git-history

* Wed Sep 02 2020 Sergey V Turchin <zerg@altlinux.org> 4.4.2-alt1
- new version

* Fri Aug 28 2020 Sergey V Turchin <zerg@altlinux.org> 4.4.1-alt2
- Fix load Qt translation

* Tue Aug 25 2020 Sergey V Turchin <zerg@altlinux.org> 4.4.1-alt1
- New version

* Tue Apr 21 2020 Pavel Moseev <mars@altlinux.org> 4.2.5-alt3
- Fix launch of Veyon in ALT Workstation x86_64 (closes: #37950)

* Wed Jan 15 2020 Pavel Moseev <mars@altlinux.org> 4.2.5-alt2
- Fix launch of Veyon. Use pkexec instead of gksudo and kdesudo (closes: #37651)

* Tue Oct 22 2019 Pavel Moseev <mars@altlinux.org> 4.2.5-alt1
- Initial release for ALT Linux
