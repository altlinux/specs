Name: clipit
Version: 1.4.5
Release: alt1

Summary: Lightweight GTK+ clipboard manager

License: GPL-3.0-or-later AND LGPL-2.1-or-later
Group: Graphical desktop/GNOME
URL: https://github.com/CristianHenzel/ClipIt
# Source-url: https://github.com/CristianHenzel/ClipIt/archive/refs/tags/v%version.tar.gz
Source: %name-%version.tar
Patch0: clipit-c99.patch
Patch1: incompatible-pointer-types.patch
Patch2: clipit-pr211-c23-function-prototype.patch
Patch3: 0001-Autostart-in-MATE.patch
Patch4: clipit-1.4.5-force-gdk_backend-x11.patch
Patch5: clipit-appindicator-init.patch
Patch6: clipit-empty-window-filter.patch

BuildRequires: gcc autoconf automake intltool gettext-tools desktop-file-utils
BuildRequires: pkgconfig(gtk+-3.0) pkgconfig(x11)
BuildRequires: pkgconfig(ayatana-appindicator3-0.1)

# Invoked through a shell string for the optional automatic paste action.
Requires: /usr/bin/xdotool

%description
ClipIt is a lightweight GTK+ clipboard manager forked from Parcellite.
It saves and searches clipboard history, provides global hotkeys, executes
custom actions on clipboard items and excludes selected items from history.

%prep
%setup
%patch0 -p1
%patch1 -p1
%patch2 -p1
%patch3 -p1
%patch4 -p1
%patch5 -p1
%patch6 -p1
sed -i '/^_Comment\[hr\]=/d' data/clipit*.desktop.in

%build
./autogen.sh
%configure --with-gtk3 --enable-appindicator
%make_build

%install
%makeinstall_std
desktop-file-install --delete-original --remove-category=Application \
    --dir=%buildroot%_desktopdir %buildroot%_desktopdir/%name.desktop
%find_lang %name

%check
desktop-file-validate %buildroot%_desktopdir/%name.desktop

%files -f %name.lang
%doc AUTHORS COPYING ChangeLog README.md
%_bindir/%name
%_desktopdir/%name.desktop
%_sysconfdir/xdg/autostart/%name-startup.desktop
%_iconsdir/hicolor/scalable/apps/%name-trayicon*.svg
%_man1dir/%name.1*

%changelog
* Sun Nov 29 2026 Vitaly Lipatov <lav@altlinux.ru> 1.4.5-alt1
- initial build for Sisyphus (closes: #30876)

