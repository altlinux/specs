%define _unpackaged_files_terminate_build 1

%define brand alt
%define Brand ALT
%define theme education
%define Theme Education
%define codename FalcoVespertinus
%define status %nil
%define status_en %nil
%define flavour %brand-%theme

%define gtk_theme Breeze
%define kde_theme Breeze
%define base_icon_theme Papirus-Edu
%define icon_theme %flavour
%define window_theme Smoothwall-Breeze
%define xfce_default_background xfce-x.svg
%define def_desktop_wallpaper /usr/share/design-current/backgrounds/default.png

# Enable compositing on ix86 and x86_64 only
%ifarch %ix86 x86_64 aarc64
%define xfwm4_compositing true
%else
%define xfwm4_compositing false
%endif

%define design_graphics_abi_epoch 0
%define design_graphics_abi_major 12
%define design_graphics_abi_minor 0
%define design_graphics_abi_bugfix 0

%ifdef _priority_distbranch
%define altbranch %_priority_distbranch
%else
%define altbranch sisyphus
%endif

Name: branding-%flavour
Version: 11.3
Release: alt2

BuildRequires(pre): rpm-macros-branding
BuildRequires: libalternatives-devel
BuildRequires: qt6-base-devel

# for licenses
BuildRequires: distro-licenses >= 1.3-alt1

BuildRequires: ImageMagick-tools fontconfig libGConf-devel fribidi fonts-ttf-dejavu

Source: branding.tar

Group: Graphics
Summary: System/Base
License: GPL-2.0+

%define distro_name ALT Education %version%status_en
%define distro_name_ru Альт Образование %version%status
%define distro_logo alt-education-desktop

%description
Distro-specific packages with design and texts for %distro_name.

%description -l ru_RU.UTF-8
Пакеты оформления для дистрибутива %distro_name_ru.

%package bootloader
Group:   System/Configuration/Boot and Init
Summary: Graphical boot logo for grub2, lilo and syslinux
Summary(ru_RU.UTF-8): Тема для экрана выбора вариантов загрузки (lilo и syslinux)
License: GPL-2.0

Requires(pre): coreutils
Provides:  design-bootloader-system-%theme design-bootloader-livecd-%theme design-bootloader-livecd-%theme design-bootloader-%theme branding-alt-%theme-bootloader
%branding_add_conflicts %flavour bootloader

%define grub_normal light-gray/black
%define grub_high white/dark-gray

%description bootloader
Here you find the graphical boot logo for %distro_name.
Suitable for both lilo and syslinux.

%description bootloader -l ru_RU.UTF-8
В данном пакете находится тема для экрана выбора вариантов загрузки (lilo и syslinux)
для дистрибутива %distro_name_ru.

%package bootsplash
Summary:  Theme for splash animations during bootup
Summary(ru_RU.UTF-8): Тема для экрана загрузки для дистрибутива %distro_name_ru
License:  Distributable
Group:    System/Configuration/Boot and Init
Provides: plymouth-theme-%theme
Requires: plymouth-theme-bgrt-alt
Requires: plymouth-plugin-two-step
Requires: plymouth-plugin-label
Requires: fonts-ttf-dejavu
Requires(pre): plymouth

%branding_add_conflicts %flavour bootsplash

%description bootsplash
This package contains graphics for boot process for %distro_name
(needs console splash screen enabled).

%description bootsplash -l ru_RU.UTF-8
В данном пакете находится тема для экрана загрузки для дистрибутива
%distro_name_ru.

%package alterator
Summary: Design for alterator for %distro_name
Summary(ru_RU.UTF-8): Тема для "Центра управления системой" и QT для дистрибутива %distro_name_ru
License: GPL
Group: System/Configuration/Other
BuildArch: noarch
Provides: design-alterator-browser-%theme  branding-alt-%theme-browser-qt branding-altlinux-%theme-browser-qt
Provides: alterator-icons design-alterator design-alterator-%theme
Requires: fonts-ttf-roboto

%branding_add_conflicts %flavour alterator
Obsoletes: design-alterator-server design-alterator-desktop design-altertor-browser-desktop design-altertor-browser-server branding-altlinux-backup-server-alterator
Requires(post,preun): alternatives >= 0.2 alterator

%description alterator
Design for QT and web alterator for %distro_name.

%description alterator -l ru_RU.UTF-8
В данном пакете находится тема для "Центра управления системой" (Alterator)
и модулей библиотеки QT для дистрибутива %distro_name_ru.

%package graphics
Summary: Design for %distro_name
Summary(ru_RU.UTF-8): Тема для дистрибутива %distro_name_ru
License: Different licenses
Group: Graphics
BuildArch: noarch
Provides: design-graphics-%theme
Provides: design-graphics = %design_graphics_abi_major.%design_graphics_abi_minor.%design_graphics_abi_bugfix

Requires(post,preun): alternatives >= 0.2
Requires: icon-theme-Papirus-Education
%branding_add_conflicts %flavour graphics

%description graphics
This package contains some graphics for %distro_name design.

%description graphics -l ru_RU.UTF-8
В данном пакете находится необходимые графические элементы для дистрибутива
%distro_name_ru.

%define provide_list altlinux fedora redhat system altlinux
%define obsolete_list altlinux-release fedora-release redhat-release

%package release
BuildArch: noarch
Summary:  %distro_name release file
Summary(ru_RU.UTF-8): Описание дистрибутива %distro_name_ru
License:  Distributable
Group:    System/Configuration/Other
Provides: %(for n in %provide_list; do echo -n "$n-release = %version-%release "; done) altlinux-release-%theme  branding-alt-%theme-release
Obsoletes: %obsolete_list
%branding_add_conflicts %flavour release
Requires: pam-limits-desktop
Requires: alt-os-release
Requires: alt-editions-education
Conflicts: altlinux-release-%altbranch

%description release
%distro_name release file.

%description release -l ru_RU.UTF-8
В данном пакете находится описание дистрибутива %distro_name_ru.

%package notes
BuildArch: noarch
Provides:  alt-license-theme = %version alt-notes-%theme
Summary:   Distribution license and release notes
Summary(ru_RU.UTF-8): Лицензия и дополнительные сведения для дистрибутива %distro_name_ru
License:   Distributable
Group:     Documentation
%branding_add_conflicts %flavour notes

%description notes
Distribution license and release notes

%description notes -l ru_RU.UTF-8
В данном пакете находится лицензия и дополнительные сведения
для дистрибутива %distro_name_ru.

%package kde-settings
BuildArch: noarch
Summary: KDE settings for %distro_name (for KDE4 and KF5)
License: Distributable
Group:   Graphical desktop/KDE
Requires(pre): %name-graphics
Requires: %name-system-settings
Requires: %name-graphics = %EVR
Requires: shared-desktop-icons
Requires: konsole-colorscheme-SolarizedPastel
Requires: papirus-icon-theme
Requires: gtk-theme-breeze
Requires: plasma6-breeze
Requires: fonts-ttf-liberation
Requires: fonts-ttf-google-droid-sans-mono
Requires: document-templates
Requires: lightdm-kde-greeter
Provides: branding-%flavour-kde4-settings = %version-%release
Obsoletes: branding-%flavour-kde4-settings < %version-%release
%branding_add_conflicts %flavour kde-settings
%branding_add_conflicts %flavour kde4-settings

%description kde-settings
KDE settings for %distro_name (for KDE4 and KF5)

%package xfce-settings
Summary: Default settings for XFCE for %distro_name
License: Distributable
Group: Graphical desktop/XFce
Requires: %name-system-settings
Requires: etcskel
Requires: fonts-ttf-liberation
Requires: fonts-ttf-google-droid-sans-mono
Requires: fonts-ttf-google-noto-sans
Requires: gnome-icon-theme
# Specified themes
Requires: papirus-icon-theme
Requires: gtk-theme-breeze
Requires: xfwm4-theme-Smoothwall-Breeze
Requires(post): lightdm-gtk-greeter
# XFCE plugins
Requires: xfce4-whiskermenu-plugin
Requires: xfce4-pulseaudio-plugin
Requires: branding-%brand-%theme-graphics
Requires(pre): libgtk+2
Requires: lightdm-gtk-greeter
%branding_add_conflicts %flavour xfce-settings

%description xfce-settings
XFCE settings for %distro_name

%package slideshow
Summary: Slideshow for %distro_name installer
Summary(ru_RU.UTF-8): Изображения для организации "слайдшоу" в установщике дистрибутива %distro_name_ru
License: Distributable
Group: System/Configuration/Other
BuildArch: noarch
%branding_add_conflicts %flavour slideshow

%description slideshow
Slideshow for %distro_name installer.

%description slideshow -l ru_RU.UTF-8
В данном пакете находятся изображения для организации "слайдшоу" в установщике
дистрибутива %distro_name_ru.

%package indexhtml
BuildArch: noarch
Summary:  HTML welcome page for %distro_name
Summary(ru_RU.UTF-8): Стартовая страница для дистрибутива %distro_name_ru
License:  distributable
Group:    System/Base
Provides: indexhtml indexhtml-%theme = %version indexhtml-Desktop = 1:5.0
%branding_add_conflicts %flavour indexhtml

Requires: xdg-utils
Requires: docs-alt-%theme
Requires: shared-desktop-icons
Requires(post): indexhtml-common

%description indexhtml
%distro_name welcome page.

%description indexhtml -l ru_RU.UTF-8
В данном пакете содержится стартовая страница для дистрибутива
%distro_name_ru.

%package menu
Summary: Menu for %distro_name
License: Distributable
Group: Graphical desktop/Other
Requires(pre): altlinux-freedesktop-menu-common
Requires: altlinux-freedesktop-menu-common
%branding_add_conflicts %flavour menu

%description menu
Menu for %distro_name

%package system-settings
BuildArch: noarch
Summary: Some system settings for %distro_name
License: GPL-2.0
Group: System/Base
%branding_add_conflicts %flavour system-settings
Conflicts: branding-xalt-kworkstation-graphics
# Dropped with nothing to replace them, and this package is what cleans the
# ~/.fvwm2rc and ~/.config/Trolltech.conf they handed out.
Obsoletes: %name-fvwm-settings <= 11.2-alt1
Obsoletes: %name-mate-settings <= 11.2-alt1

%description system-settings
Some system settings for %distro_name.

%prep
%setup -n branding

cp -a /usr/share/distro-licenses/ALT_Product_License/license.ru.html.in notes/license.ru.html.in
cp -a /usr/share/distro-licenses/ALT_Product_License/license.all.html.in notes/license.all.html.in

%ifarch %e2k %ix86
# 2021: no chromium port available
grep -rl chromium xfce-settings/etcskel/.config/xfce4/panel \
		xfce-settings/xdg/xfce4/whiskermenu \
		xfce-settings/xdg/xfce4/helpers.rc |
	xargs -r -- sed -i 's,chromium,firefox,g;s,Chromium,Firefox,g'
%endif
%ifarch %e2k
# cf. rm#115880
sed -i 's,#alt-education,&-e2k,' indexhtml/index-*.html.in
%endif

%build
autoconf
THEME=%theme CTHEME=%Theme NAME='%Brand %Theme' BRAND_FNAME='%brand' BRAND='%brand' STATUS_EN=%status_en STATUS=%status VERSION=%version PRODUCT_NAME_RU='%distro_name_ru' PRODUCT_NAME='%distro_name' PRODUCT_LOGO='%distro_logo' CODENAME='%codename' GTK_THEME='%gtk_theme' KDE_THEME='%kde_theme' ICON_THEME='%icon_theme' BASE_ICON_THEME='%base_icon_theme' WINDOW_THEME='%window_theme' XFWM4_COMPOSITING='%xfwm4_compositing' BRANCH='%altbranch' ./configure
make

%install
%makeinstall

# Move os-release to /usr/lib
mkdir -p %buildroot%_libexecdir
mv %buildroot%_sysconfdir/os-release %buildroot%_libexecdir/os-release

find %buildroot -name \*.in -delete

#edition
mkdir -p %buildroot/%_sysconfdir/dconf/db/default.d/
install systemd/99-edition %buildroot/%_sysconfdir/dconf/db/default.d/

%post bootloader
. shell-config
shell_config_set /etc/sysconfig/grub2 GRUB_THEME /boot/grub/themes/%theme/theme.txt
#shell_config_set /etc/sysconfig/grub2 GRUB_THEME /boot/grub/themes/%theme
shell_config_set /etc/sysconfig/grub2 GRUB_COLOR_NORMAL %grub_normal
shell_config_set /etc/sysconfig/grub2 GRUB_COLOR_HIGHLIGHT %grub_high

%post indexhtml
%_sbindir/indexhtml-update

%files bootloader
/boot/grub/themes/%theme

#bootsplash
%post bootsplash
%ifarch %ix86 x86_64 aarch64
subst "s/Theme=.*/Theme=%theme/" /etc/plymouth/plymouthd.conf
%endif

%post xfce-settings
subst 's/^#\?theme-name=.*/theme-name=%gtk_theme/' /etc/lightdm/lightdm-gtk-greeter.conf ||:
subst 's/^#\?icon-theme-name=.*/icon-theme-name=%icon_theme/' /etc/lightdm/lightdm-gtk-greeter.conf ||:
subst 's/^#\?indicators=.*/indicators=~clock;~spacer;~host;~spacer;~session;~layout;~a11y;~power/' /etc/lightdm/lightdm-gtk-greeter.conf ||:
subst 's/^#\?clock-format=.*/clock-format=%A, %x %H:%M/' /etc/lightdm/lightdm-gtk-greeter.conf ||:
# A root session goes through no login shell, so XDG_CONFIG_DIRS never
# reaches it and this is the only GTK2 slot left.
grep -q '^gtk-theme-name' /etc/gtk-2.0/gtkrc 2>/dev/null ||
	cat %_datadir/branding-%flavour/xdg/gtk-2.0/gtkrc >> /etc/gtk-2.0/gtkrc ||:
# Set default background
if [ "$(readlink %_datadir/backgrounds/xfce/default-background)" != "%def_desktop_wallpaper" ]; then                                                                                          
    ln -sf "%def_desktop_wallpaper" %_datadir/backgrounds/xfce/default-background ||:
fi

%postun xfce-settings
# Restore default Xfce-4.20 background
if [ "$1" -eq 0 ] && \
        [ "$(readlink %_datadir/backgrounds/xfce/default-background)" = "%def_desktop_wallpaper" ] \
        [ -e %_datadir/backgrounds/xfce/%xfce_default_background ]; then
    ln -sf %xfce_default_background %_datadir/backgrounds/xfce/default-background ||:
fi

%files alterator
%config %_altdir/*.rcc
/usr/share/alterator-browser-qt/design/*.rcc
/usr/share/alterator/design/*

%files graphics
%config /etc/alternatives/packages.d/%name-graphics
%_datadir/design
%_iconsdir/hicolor/*/apps/alt-%theme.svg
%_iconsdir/%icon_theme

%files bootsplash
%_datadir/plymouth/themes/%theme/*
%_pixmapsdir/system-logo.png

%files release
%_sysconfdir/altlinux-release
%_sysconfdir/fedora-release
%_sysconfdir/redhat-release
%_sysconfdir/system-release
%_libexecdir/os-release
%_sysconfdir/buildreqs/packages/ignore.d/*
%_sysconfdir/dconf/db/default.d/*

%files notes
%_datadir/alt-notes/*

%files kde-settings
%_datadir/konsole/%Theme.profile
%_datadir/kio_desktop/DesktopLinks/Home.desktop
%_datadir/kio_desktop/DesktopLinks/trash.desktop
%attr(0755,root,root) %_datadir/Desktop/Home.desktop
%attr(0755,root,root) %_datadir/Desktop/trash.desktop
%_datadir/branding-%flavour/xdg/k*
%_datadir/branding-%flavour/xdg/plasmashellrc
%dir %_sysconfdir/xdg/plasma-workspace
%dir %_sysconfdir/xdg/plasma-workspace/env
%_sysconfdir/xdg/plasma-workspace/env/zz-branding-%flavour.sh
# No system-level merge for the applet layout (ShellCorona falls back to the
# default layout only when no containment loads at all) -- stays in skel.
/etc/skel/.config/plasma-org.kde.plasma.desktop-appletsrc
%_datadir/wallpapers/alt-education/
%_datadir/plasma/look-and-feel/org.altlinux.education.desktop/

%files xfce-settings
%_sysconfdir/X11/profile.d/zdg-move-templates.sh
/etc/skel/XDG-Templates.skel/
/etc/skel/.config/xfce4
/etc/skel/.face
/etc/skel/.local
%_datadir/branding-%flavour/xdg/gtk-2.0/
%_datadir/branding-%flavour/xdg/Thunar/
%_datadir/branding-%flavour/xdg/xfce4/
%_datadir/branding-%flavour/xdg/xfce-mimeapps.list

%files slideshow
/etc/alterator/slideshow.conf
/usr/share/install2/slideshow

%define indexhtmldir %_defaultdocdir/indexhtml

%files indexhtml
%ghost %_defaultdocdir/indexhtml/index.html
%_defaultdocdir/indexhtml/*
%_desktopdir/*
%_datadir/kio_desktop/DesktopLinks/indexhtml.desktop
%attr(0755,root,root) %_datadir/Desktop/indexhtml.desktop
%_iconsdir/hicolor/*/apps/alt-%theme-desktop.svg

%files menu
/usr/share/slinux-style
/etc/xdg/menus/xfce-applications-merged/50-xfce-applications.menu
/usr/share/desktop-directories/altlinux-wine.directory

%files system-settings
%config %_sysconfdir/polkit-1/rules.d/*.rules
%_sysconfdir/profile.d/zz-branding-%flavour.sh
%dir %_datadir/branding-%flavour
%dir %_datadir/branding-%flavour/xdg
# gtk.css has no system-level slot at all: GtkSettings only ever loads
# $XDG_CONFIG_HOME/gtk-3.0/gtk.css -- stays in skel.
/etc/skel/.config/gtk-3.0
%config %_sysconfdir/fonts/conf.d/12-branding-%flavour.conf
%_datadir/vim/vimfiles/plugin/branding-%flavour.vim
%_datadir/branding-%flavour/xdg/gtk-3.0/
%_datadir/branding-%flavour/recoll/
%_datadir/branding-%flavour/xdg-data/

%changelog
* Mon Dec 21 2026 Ajrat Makhmutov <rauty@altlinux.org> 11.3-alt2
- Update the Russian and English installer slides about ALT Academy and Dzen.
- Add a QR code for the BaseALT channel on MAX in both languages.

* Sat Dec 12 2026 Ajrat Makhmutov <rauty@altlinux.org> 11.3-alt1
- Version bump.

* Mon Oct 26 2026 Ajrat Makhmutov <rauty@altlinux.org> 11.2-alt6
- Open files and folders in KDE with a double click; single
  click is still available in the system settings.
- Show the edition logo instead of the generic ALT penguin
  in the control centre (Closes: 60942).

* Mon Oct 19 2026 Ajrat Makhmutov <rauty@altlinux.org> 11.2-alt5
- Lowercase the codename in os-release: it came out as FalcoVeswertinls.
- Slides:
  + Fix the wrong preposition on a Russian slide.
  + Name the video service Dzen, not Yandex Dzen.
  + Fix the nested quotes and the spacing after a year.
- Keep the license agreement icon off the KDE desktop of new users.
- Drop the unused colour values computed with bc, and the bc build dependency.

* Tue Oct 13 2026 Ajrat Makhmutov <rauty@altlinux.org> 11.2-alt4
- Highlight the module link with keyboard focus on the main page
  of the classic control center (Closes: 60963).
- Show the boot menu hint in the chosen boot language, not always in Russian.

* Thu Oct 08 2026 Ajrat Makhmutov <rauty@altlinux.org> 11.2-alt3
- Fix the "from simple to complex" typo on a Russian slide (Closes: 59611).
- Spell the company name BaseALT on the English slides
  and the welcome page (Closes: 60203).
- Keep installer section contents below their titles after Font+ in Help:
  drop the border rule from group boxes (Closes: 45989, 57876).
- menu:
  + Show lightdm-settings under Settings in Xfce (Closes: 46682).
  + Keep only the rules the Xfce menu adds to the ALT one, and drop the
    medit and codeblocks overrides that no longer change anything.
- Name what our defaults refer to by the ids the programs look up:
  + Open pictures in ristretto under Xfce: it now installs
    org.xfce.ristretto.desktop, so the old id was skipped.
  + Name the KRunner plugins by their Plasma 6 ids. Only AppStream
    differs from ALT's defaults, and it stays off.
  + Point the preferred browser at firefox where chromium is missing.
- Stop handing out xfce4-power-manager runtime state, which made it
  write 1 into the kernel's brightness_switch_enabled on exit.
- Drop more settings that equal the defaults of the programs reading them:
  + Xfce: the Whisker properties defaults.rc already holds, the panel
    properties nothing reads, double click time, workspace names, the
    toolbar icon size, desktop icon positions, the thunar-volman
    commands and every preferred application except the browser.
  + GTK: the theme includes and the options GTK sets or ignores itself.
  + KDE: the widget style, the Konsole defaults, the lock screen
    wallpaper and what Plasma writes into the applet layout by itself.
- Drop the greeter cursor workaround, not installed since 2019.

* Mon Sep 21 2026 Ajrat Makhmutov <rauty@altlinux.org> 11.2-alt2
- Ship the desktop defaults system-wide instead of /etc/skel, which is
  copied once at account creation and so never reaches an account that
  already exists:
  + Put our own directory first in XDG_CONFIG_DIRS and XDG_DATA_DIRS from
    one snippet in /etc/profile.d, linked into the Plasma session env
    directory, the only slot a Wayland session is sure to read.
  + Move the xfconf channels, the Thunar and Whisker menu files, the
    KConfig defaults, GTK, recoll, fontconfig and vim there. Only what
    has no system-wide slot stays in skel: gtk.css, the panel launcher
    items and the Plasma applet layout.
  + Mask the alterator-notes license launcher through the data layer
    instead of a copy in every home directory.
- Reduce what we ship to the settings that differ from the defaults of
  the programs that read them:
  + Drop the xfce4-screensaver, keyboard-layout, keyboards and
    xfce4-settings-manager channels and the empty Thunar accels file.
  + Trim the xfwm4, xsettings, xfce4-desktop, xfce4-notifyd, power
    manager, Thunar and KDE files to our own values.
  + Stop listing properties without a value: xfconf does not fall back
    to the system file merged before ours, it erases what that file set,
    which is how the failsafe session lost its client list.
  + Keep the keyboard shortcuts in the default profile; the custom one
    replaces the stock set wholesale, which had taken away Ctrl+Alt+T
    and the window tiling keys.
  + Read the terminal defaults from the xfconf channel: terminalrc is
    consulted once and copied into the user's own configuration.
- Drop defaults whose program the edition no longer ships: audacious,
  .wm-select, the xscreensaver and tracker-store autostart, the orage
  clock, xfce4-mixer, xfce4-volumed-pulse, nm-applet and the Qt 4 style
  override. Point the rest at programs that are installed: catfish for
  the Thunar search action, vlc and parole for discs, xfburn for burning.
- Drop the fvwm-settings and mate-settings subpackages and obsolete them.
- kde-settings:
  + Give the global theme the appearance keys Plasma caches in
    kdedefaults, where a previously active theme keeps shadowing ours.
  + Stop masking the kgpg autostart: the installer offers one desktop
    environment per system, so an Xfce one has neither this package nor
    kgpg itself.
  + Take over the Plasma session environment drop-in.
- xfce-settings: Bind Super+L to the screen lock and
  Super+Esc to the task manager, the way KDE does.
- menu: Stop hiding the mc entries, the Wine
  console and minesweeper (Closes: 42419).

* Tue Jul 07 2026 Ajrat Makhmutov <rauty@altlinux.org> 11.2-alt1
- New version.
- kde-settings:
  + Drop stale snapshot cruft from skel configs.
  + Set branding wallpaper on all monitors (Closes: 56605).
- system-settings: Hide the alterator-notes License agreement launcher in DE menus.
- os-release: Set RELEASE_TYPE=stable.

* Sun Jun 28 2026 Ajrat Makhmutov <rauty@altlinux.org> 11.1-alt8
- bootsplash: switch active Plymouth theme to a localized two-step theme
  (reuses bgrt-alt assets) with an [updates] section for server-apps
  first-boot progress.

* Fri Jun 05 2026 Ajrat Makhmutov <rauty@altlinux.org> 11.1-alt7
- kde-settings:
  + Add Home and Trash icons to the KDE desktop.
  + Pin Chromium in the task manager instead of a separate icon.
- xfce-settings: Blank the Xfce screensaver instead of random hacks.

* Thu May 14 2026 Grant Makyan <karonus@altlinux.org> 11.1-alt6
- kde-settings: Show date below time in digital clock. (closes: 59178)
- kde-settings: Disable digital clock auto font size.

* Wed Apr 22 2026 Ajrat Makhmutov <rauty@altlinux.org> 11.1-alt5
- Scale installer background image (Closes: 49314) (thanks to zerg).
- Align the os-release with current ALT wiki format recommendations.

* Mon Apr 13 2026 Fedor Moseichuck <phobos@altlinux.org> 11.1-alt4
- menu: remove apps from hidden

* Sat Feb 14 2026 Anton Midyukov <antohami@altlinux.org> 11.1-alt3
- NMU: Cleanup obsoletes gfxboot and /boot/splash (fix FBFS).
- NMU: xfce-settings: enable compositing on aarch64.

* Tue Dec 23 2025 Ajrat Makhmutov <rauty@altlinux.org> 11.1-alt2
- Remove duplicate link to Yandex zen channel Basealt in indexhtml.
- Update product-logo.png.
- Update grub.jpg.
- Return grub config and remove language setting up in grub.

* Tue Sep 30 2025 Ajrat Makhmutov <rauty@altlinux.org> 11.1-alt1
- Add default edition to os-release and dconf.
- Return indexhtml to menu and desktop.

* Mon Sep 01 2025 Ajrat Makhmutov <rauty@altlinux.org> 11.0-alt8
- Update links and navigation in the "About" page (indexhtml):
  + Update telegram channel link URL.
  + Update links to English pages.
  + Remove the course schedule URL because it leads to a 404 error.
  + Update feedback link URL.
  + Improve navigation and add new links.

* Thu Aug 28 2025 Ajrat Makhmutov <rauty@altlinux.org> 11.0-alt7
- Add BUILD_ID, ALT_BRANCH_ID, DOCUMENTATION_UR, SUPPORT_URL,
  VARIANT and VARIANT_ID to the os-release.
- Replace hardcoded branch name with a variable in the index.html files.

* Mon Aug 18 2025 Anton Midyukov <antohami@altlinux.org> 11.0-alt6
- NMU:
  + indexhtml: fix COPYRIGHT
  + notes: replace http with https in links
  + use qt6 for build

* Sun Jul 06 2025 Anton Midyukov <antohami@altlinux.org> 11.0-alt5
- NMU: release: do not package /etc/os-release (ALT #55061).

* Sat Jun 21 2025 Andrey Cherepanov <cas@altlinux.org> 11.0-alt4
- browser-qt: strictly used theme Fusion for installer.

* Wed Jun 18 2025 Andrey Cherepanov <cas@altlinux.org> 11.0-alt3
- indexhtml: removed from menu and desktop.

* Fri Jun 13 2025 Andrey Cherepanov <cas@altlinux.org> 11.0-alt2
- xfce-settings: adapted for Xfce-4.20.

* Mon Jun 09 2025 Andrey Cherepanov <cas@altlinux.org> 11.0-alt1
- Release 11.0.

* Tue May 06 2025 Andrey Cherepanov <cas@altlinux.org> 11.0-alt0.8.beta
- Removed beesu (ALT #54144).

* Tue Apr 08 2025 Andrey Cherepanov <cas@altlinux.org> 11.0-alt0.7.beta
- Updated slideshow.

* Thu Mar 20 2025 Andrey Cherepanov <cas@altlinux.org> 11.0-alt0.6.beta
- system-settings conflicted with branding-xalt-kworkstation-graphics.
- system-settings: packaged all other autstart override rules.

* Mon Mar 17 2025 Andrey Cherepanov <cas@altlinux.org> 11.0-alt0.5.beta
- kde-settings: returned chromium icon to panel.
- kde-settings: adapted Plasma settings for KDE6.
- Set lightdm-kde-greeter for KDE, lightdm-gtk-greeter for XFCE.

* Tue Feb 25 2025 Andrey Cherepanov <cas@altlinux.org> 11.0-alt0.4.beta
- 11.0 beta
- Added new slides for slideshow (slitted by languages).
- indexhtml: used current copyright year (ALT #47218)
- Used wallpapers for 11.0.

* Thu Dec 12 2024 Andrey Cherepanov <cas@altlinux.org> 11.0-alt0.3.alpha
- Used gtk-theme-breeze and plasma6-breeze
- kde-settings: used konsole-colorscheme-SolarizedPastel

* Sat Jul 20 2024 Andrey Cherepanov <cas@altlinux.org> 11.0-alt0.2.alpha
- Used licenses from distro-licenses.

* Fri Apr 19 2024 Andrey Cherepanov <cas@altlinux.org> 11.0-alt0.1.alpha
- Alpha version of 11.0.
- xfce-settings: use clock applet instead of datetime.
- kde-settings: use themed profile instead of hardcoded.
- bootspash: use plymouth-theme-bgrt-alt.

* Thu Nov 02 2023 Michael Shigorin <mike@altlinux.org> 10.2-alt3.1
- E2K: link to platform-specific distribution manual (rm#115880)

* Tue Sep 26 2023 Andrey Cherepanov <cas@altlinux.org> 10.2-alt3
- menu: hided duplicate menu entries for desktop files from xfce4-settings.

* Mon Aug 28 2023 Andrey Cherepanov <cas@altlinux.org> 10.2-alt2
- os-release: added LOGO to /etc/os-release (ALT #47292).
- xfce-settings: reduced size for power and sound icons on panel.

* Mon Jul 31 2023 Andrey Cherepanov <cas@altlinux.org> 10.2-alt1
- New version.
- Generated well-formed desktop files for hidden menu items.
- Updated Russian license text.

* Wed Jan 18 2023 Andrey Cherepanov <cas@altlinux.org> 10.1-alt8
- Fixed missing chromium for panel icon (ALT #44938).

* Mon Nov 07 2022 Andrey Cherepanov <cas@altlinux.org> 10.1-alt7
- indexhtml: rewrite indexhtml pages.

* Fri Sep 30 2022 Andrey Cherepanov <cas@altlinux.org> 10.1-alt6
- Added wallpapers from ALT Education 9.0.

* Wed Sep 07 2022 Andrey Cherepanov <cas@altlinux.org> 10.1-alt5
- Used Papirus-Edu name for icon theme.

* Wed Sep 07 2022 Andrey Cherepanov <cas@altlinux.org> 10.1-alt4
- Required complete icon pack papirus-icon-theme for all desktop environments.

* Fri Sep 02 2022 Andrey Cherepanov <cas@altlinux.org> 10.1-alt3
- Use icon theme Papirus-Education.

* Wed Jul 27 2022 Andrey Cherepanov <cas@altlinux.org> 10.1-alt2
- xfce-settings: Add search action to thunar menu (thanks sem@).

* Thu Apr 07 2022 Andrey Cherepanov <cas@altlinux.org> 10.1-alt1
- Remove overrided Veyon menu items because they are now localized.
- Remove unsupported Facebook group.
- bootsplash: more narrow and short progressbar.
- slides: update QR-code for Youtube channel.
- xfce-settings: add power-manager-plugin to panel.

* Tue Dec 21 2021 Andrey Cherepanov <cas@altlinux.org> 10.0-alt3
- Add missing TryExec for overrided menu entries.

* Tue Nov 30 2021 Andrey Cherepanov <cas@altlinux.org> 10.0-alt2
- Use gtk theme Breeze-Education.

* Thu Nov 11 2021 Andrey Cherepanov <cas@altlinux.org> 10.0-alt1
- Release 10.0.

* Tue Nov 09 2021 Andrey Cherepanov <cas@altlinux.org> 10.0-alt0.5rc
- 10.0 RC1.

* Wed Oct 20 2021 Andrey Cherepanov <cas@altlinux.org> 10.0-alt0.4.beta
- browser-qt: use widget and icon theme from branding.
- slideshow: update slides.
- kde5: add krunner with calculator and search for applications in menu.
- kde5: disable NumLock at startup.
- xfce-settings: disable CSD for dialogs.
- Set default user face to alt-education-desktop.svg.
- browser-qt: set darkgray color for section link in main window.
- ahttp: adapt css for brand colors.
- indexhtml: set pale background for links in brand color.
- indexhtml: update company logo.
- xfce-settings: decrease clock fonts to fit clock on panel.
- browser-qt: new naming for password show/hide icons.
- browser-qt: set solid color #FF9631 for prosgressbar chunk.
- menu: localize menu items on Russian.

* Fri Oct 08 2021 Andrey Cherepanov <cas@altlinux.org> 10.0-alt0.3.beta
- Use filetrigger from alt-os-release for storing installed release.
- Update slides for ALT Education 10.
- Alterator: use icons from Papirus icon theme and themed colors.
- Set gtk+2 theme for root too.
- browser-qt: use open and closed eye as password entry show/hide icons.
- gfxboot: use wallpaper with logotype.

* Thu Sep 30 2021 Andrey Cherepanov <cas@altlinux.org> 10.0-alt0.2.beta
- Use corparate colors and Roboto font.

* Mon Sep 20 2021 Andrey Cherepanov <cas@altlinux.org> 10.0-alt0.1.beta
- 10.0 beta.
- Store old values in /etc/os-release with ALT_installed_ prefix.

* Thu Aug 05 2021 Andrey Cherepanov <cas@altlinux.org> 9.2-alt5
- Fix trembling hovered buttons in ahttpd.
- Move templates to package document-templates.

* Mon May 17 2021 Andrey Cherepanov <cas@altlinux.org> 9.2-alt4
- Replace smplayer by vlc as default player (it has best perfomance on aarch64).

* Wed May 12 2021 Dmitry Terekhin <jqt4@altlinux.org> 9.2-alt3
- Convert xfce-settings to architecture-dependent

* Thu May 06 2021 Andrey Cherepanov <cas@altlinux.org> 9.2-alt2
- Disable forced icon theme Oxygen for LibreOffice

* Fri Apr 30 2021 Andrey Cherepanov <cas@altlinux.org> 9.2-alt1
- 9.2 release.

* Thu Apr 29 2021 Michael Shigorin <mike@altlinux.org> 9.2-alt0.9.rc1.1
- E2K: s/chromium/firefox/g

* Tue Apr 27 2021 Andrey Cherepanov <cas@altlinux.org> 9.2-alt0.9.rc1
- Use Smoothwall-Breeze window theme in XFCE.

* Mon Apr 26 2021 Andrey Cherepanov <cas@altlinux.org> 9.2-alt0.8.rc1
- 9.2 rc1.
- whisker menu: Use dm-tool to switch users.

* Fri Apr 23 2021 Andrey Cherepanov <cas@altlinux.org> 9.2-alt0.7.beta
- Do not obsolete packages itself without version.
- Replace gksu by beesu.

* Thu Apr 15 2021 Evgeny Sinelnikov <sin@altlinux.org> 9.2-alt0.6.beta
- Enable boot branding for all platforms

* Thu Apr 15 2021 Evgeny Sinelnikov <sin@altlinux.org> 9.2-alt0.5.beta
- Enable xfce4 compositing on ix86 and x86_64 only

* Thu Apr 15 2021 Evgeny Sinelnikov <sin@altlinux.org> 9.2-alt0.4.beta
- Disable gfxboot and splash building for aarch64

* Wed Apr 14 2021 Andrey Cherepanov <cas@altlinux.org> 9.2-alt0.3.beta
- Package grub theme for aarch64.

* Mon Apr 12 2021 Andrey Cherepanov <cas@altlinux.org> 9.2-alt0.2.beta
- installer: add logo to bottom left corner.

* Sat Apr 03 2021 Andrey Cherepanov <cas@altlinux.org> 9.2-alt0.1.beta
- 9.2 beta
- Fix links and update copyright years in indexhtml.
- Fix overrided menu item for missing application behaviour.

* Tue Jun 30 2020 Andrey Cherepanov <cas@altlinux.org> 9.1-alt1
- 9.1
- Return idle3 to menu and complete its localization.

* Mon Jun 22 2020 Andrey Cherepanov <cas@altlinux.org> 9.1-alt0.3
- 9.1rc1.
- menu: add localization to some menu items, hide idle3.

* Wed Jun 03 2020 Andrey Cherepanov <cas@altlinux.org> 9.1-alt0.2
- 9.1beta.
- bootsplash: adjust bar to fit discrete step and complete fill.

* Mon May 25 2020 Andrey Cherepanov <cas@altlinux.org> 9.1-alt0.1
- 9.1alpha.
- Fix License tag according to SPDX.

* Sat Mar 14 2020 Andrey Cherepanov <cas@altlinux.org> 9.0-alt3
- Add OpenDocument templates for KDE5.

* Fri Nov 08 2019 Andrey Cherepanov <cas@altlinux.org> 9.0-alt2
- Package system-logo.png for Plymouth.

* Fri Aug 30 2019 Andrey Cherepanov <cas@altlinux.org> 9.0-alt1
- Release 9.0.

* Mon Aug 19 2019 Andrey Cherepanov <cas@altlinux.org> 8.93-alt1
- Beta2.
- Use icon theme Papirus-Light instead of Papirus for more contrast symbol icons.

* Fri Jul 19 2019 Andrey Cherepanov <cas@altlinux.org> 8.92-alt1
- Beta version of ALT Education 9.0.
- xfce-settings: use random screensaver by default.
- plasma: remove empty bookmarks tab in menu.

* Fri Jun 14 2019 Andrey Cherepanov <cas@altlinux.org> 8.91-alt2
- Make progressbar label brighter

* Tue Jun 11 2019 Andrey Cherepanov <cas@altlinux.org> 8.91-alt1
- Replace gnome-system-monitor for xfce4-taskmanager for Ctrl+Alt+Delete.
- Fix Plasma panel: change menu to Kickoff, set distro icon, remove lock and logout icons.

* Tue Apr 30 2019 Andrey Cherepanov <cas@altlinux.org> 8.90-alt1
- Alpha version of ALT Education 9.0.

* Thu Jan 31 2019 Andrey Cherepanov <cas@altlinux.org> 8.2-alt0.M80P.2
- Add Droid fonts used in XFCE.
- Remove overrided desktop file for system-config-printer.
- Fix menu on window key.
- Add xfce4-clipman.desktop.
- Replace standard XFCE menu by Whisker menu, mixer plugin by pulseaudio plugin.
- Simplify panel in XFCE.
- Remove Simply Linux logo and wallpapers.

* Fri May 12 2017 Andrey Cherepanov <cas@altlinux.org> 8.2-alt0.M80P.1
- New release
- Use pam-limits-desktop instead of own limits rules
- Remove altlinux.ru from files

* Fri Oct 21 2016 Andrey Cherepanov <cas@altlinux.org> 8.1-alt0.M80P.1
- Increase release number

* Thu Oct 20 2016 Andrey Cherepanov <cas@altlinux.org> 8.0-alt0.5.M80P.1
- Complete Russian localization of menu
- Update indexhtml: fix URLs of official site sections URL and books location

* Mon Sep 05 2016 Andrey Cherepanov <cas@altlinux.org> 8.0-alt0.4.M80P.1
- Use bright Education icon suitable both for light and dark backgrounds
- Rename kde4-settings to kde-settings, package Konsole profile and
  disable nm-applet.desktop autostart in KDE

* Tue Aug 30 2016 Andrey Cherepanov <cas@altlinux.org> 8.0-alt0.3.M80P.1
- Set yellow labels for gfxboot
- Use predefined boot.png with logo for grub
- Set bright color for menubar in grub

* Fri Aug 26 2016 Andrey Cherepanov <cas@altlinux.org> 8.0-alt0.2.M80P.1
- Do not require polkit-gnome
- Set SimpleSL icon theme in XFCE settings

* Fri Aug 26 2016 Andrey Cherepanov <cas@altlinux.org> 8.0-alt0.1.M80P.2
- Rebuild with conflict with branding-xalt-kworkstation

* Fri Jul 22 2016 Andrey Cherepanov <cas@altlinux.org> 8.0-alt0.1.M80P.1
- Initial build
