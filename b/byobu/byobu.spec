%define _iconsscaldir  %_iconsdir/hicolor/scalable/apps

Name: byobu
Version: 7.25
Release: alt1

Summary: Light-weight, configurable window manager built upon GNU screen

License: GPLv3
Group: Terminals
Url: https://www.byobu.org/

BuildArch: noarch

Obsoletes: screen-profiles

# byobu-config (F9 menu) imports snack lazily, autodep ignores it
Requires: python3(snack)

# Source-url: https://github.com/dustinkirkland/byobu/archive/refs/tags/%version.tar.gz
Source: %name-%version.tar

Patch1: byobu-python.patch

%filter_from_requires /\/etc\/eucalyptus\/eucalyptus.conf/d
# optional
%filter_from_requires /\/sbin\/iwconfig/d
%filter_from_requires /\/bin\/tmux/d
%filter_from_requires /\/bin\/screen/d
%filter_from_requires /\/usr\/sbin\/ioreg/d
%filter_from_requires /\/usr\/sbin\/sysctl/d

%filter_from_requires /snapd/d
%filter_from_requires /dpkg/d

# Tools and files below are used only if present (checked at run time)
%filter_from_requires /^\/etc\//d
%filter_from_requires /^\/sbin\/route$/d
%filter_from_requires /^\/usr\/bin\/\(vim\|perl\)$/d
%filter_from_requires /^\(bc\|diffutils\|lsb-release\|man-db\|net-tools\|perl-base\|psmisc\|screen\|time\|vim\|zsh\)$/d

# Status indicators and Ubuntu-specific helpers run optional tools only when
# they are present (command checks at run time), so do not pull them in
%add_findreq_skiplist %_libexecdir/%name/[!i]* %_libexecdir/%name/ip_address
%add_findreq_skiplist %_datadir/%name/tests/*
%add_findreq_skiplist %_bindir/col1 %_bindir/ctail %_bindir/manifest
%add_findreq_skiplist %_bindir/wifi-status %_bindir/whats-my-public-ip

%add_python3_path %_prefix/lib/trustmux

BuildRequires: rpm-build-python3
BuildRequires: desktop-file-utils

%description
Byobu is a GPLv3 open source text-based window manager and terminal multiplexer.
It was originally designed to provide elegant enhancements to the otherwise functional,
plain, practical GNU Screen, for the Ubuntu server distribution.
Byobu now includes an enhanced profiles, convenient keybindings,
configuration utilities, and toggle-able system status notifications
for both the GNU Screen window manager and the more modern Tmux terminal multiplexer,
and works on most Linux, BSD, and Mac distributions.

%package trustmux
Summary: Trustmux mobile companion daemon for Byobu
Group: Terminals
Requires: %name = %EVR
# imported inside functions, not seen by autodep (TLS certificate generation)
Requires: python3(cryptography)

%description trustmux
Trustmux is a web (PWA) companion for Byobu and tmux: a daemon that gives
access to tmux sessions from a mobile browser over an encrypted connection.

%prep
%setup
%patch1 -p2

rm -fv usr/bin/*.swp

%build
%autoreconf
%configure
%make_build

%install
%makeinstall_std
rm -rv %buildroot%_sysconfdir/profile.d
rm -v %buildroot/%_libexecdir/%name/apport
%__subst 's#status\[\"apport\"\]=0##g' %buildroot%_bindir/byobu-config

for po in po/*.po
do
    lang=${po#po/}
    lang=${lang%.po}
    mkdir -p %buildroot%_datadir/locale/${lang}/LC_MESSAGES/
    msgfmt ${po} -o %buildroot%_datadir/locale/${lang}/LC_MESSAGES/%name.mo
done

#use the old xterm .desktop style for while
cp -a usr/share/%{name}/desktop/%{name}.desktop.old usr/share/%{name}/desktop/%{name}.desktop
desktop-file-install --add-category=System --add-category=TerminalEmulator usr/share/%{name}/desktop/%{name}.desktop --dir %{buildroot}%{_datadir}/applications

# remove vigpg
rm %buildroot%_bindir/vigpg
rm %buildroot%_man1dir/vigpg.1

# remove purge-old-kernels (Debian/Ubuntu kernel packages only)
rm -v %buildroot%_bindir/purge-old-kernels
rm -v %buildroot%_man1dir/purge-old-kernels.1

# add icon into %_iconsdir/hicolor/scalable/apps/ from %_datadir/byobu/pixmaps/byobu.svg
mkdir -p %buildroot%_iconsscaldir
cp -p usr/share/byobu/pixmaps/byobu.svg %buildroot%_iconsscaldir

%find_lang %name

%files -f %name.lang
%exclude %_bindir/trustmux*
%exclude %_man1dir/trustmux*
%_docdir/%name/
%config %_sysconfdir/%name
%_bindir/*
%_datadir/%name
%_man1dir/*
%_libexecdir/%name/
%_desktopdir/%name.desktop
%_datadir/dbus-1/services/us.kirkland.terminals.byobu.service
%_iconsscaldir/*.svg
%_datadir/sounds/%name/

%files trustmux
%_bindir/trustmux*
%_man1dir/trustmux*
%_prefix/lib/trustmux/
%_datadir/trustmux/
%_datadir/bash-completion/completions/trustmux

%changelog
* Thu Dec 17 2026 Vitaly Lipatov <lav@altlinux.ru> 7.25-alt1
- New version 7.25
- Add missing terminal menu categories.
- fixes:
  + GHSA-r4j5-9xpp-3985: Limit memory use for chunked HTTP bodies.
  + GHSA-pcg2-g6cj-q92c: Avoid quadratic HTTP header parsing.
  + GHSA-pw9p-v7r6-gx4p: Fix open redirect in RedirectHandler.

* Wed Nov 25 2026 Vitaly Lipatov <lav@altlinux.ru> 7.24-alt1
- New version 7.24

* Sun Nov 01 2026 Vitaly Lipatov <lav@altlinux.ru> 7.23-alt1
- New version 7.23
- Add a dependency test to prevent optional requirements.

* Mon Oct 19 2026 Vitaly Lipatov <lav@altlinux.ru> 7.22-alt1
- New version 7.22
- Move Trustmux mobile companion into the separate byobu-trustmux subpackage.
- Drop automatic requires of optional tools (status indicators, helper utilities, optional editors and shells, system files): they are used only if present.
- Refresh byobu-python.patch.
- Add python3(snack) requires for byobu-config.
- Remove purge-old-kernels (works with Debian/Ubuntu kernel packages only).

* Mon Mar 09 2026 Vitaly Lipatov <lav@altlinux.ru> 6.14-alt1
- new version 6.14

* Thu Jun 19 2025 Vitaly Lipatov <lav@altlinux.ru> 6.13-alt1
- new version 6.13 (with rpmrb script)

* Sun Mar 17 2024 Vitaly Lipatov <lav@altlinux.ru> 6.12-alt1
- new version (6.12) with rpmgs script
- change Source URL to github

* Sat Aug 05 2023 Vitaly Lipatov <lav@altlinux.ru> 5.133-alt1
- new version (5.133) with rpmgs script
- switch to build from tarball, sync with Fedora

* Sat Oct 22 2011 Vitaly Kuznetsov <vitty@altlinux.ru> 2.38-alt1.1.1
- Rebuild with Python-2.7

* Tue Dec 01 2009 Eugeny A. Rostovtsev (REAL) <real at altlinux.org> 2.38-alt1.1
- Rebuilt with python 2.6

* Mon Oct 19 2009 Slava Dubrovskiy <dubrsl@altlinux.org> 2.38-alt1
- New version
- Update translation ru

* Sun Sep 06 2009 Slava Dubrovskiy <dubrsl@altlinux.org> 2.30-alt1
- New version
- Split package to several subpackage

* Sat Jun 13 2009 Slava Dubrovskiy <dubrsl@altlinux.ru> 2.10-alt1
- New version
- Remove russian translation (in upstream)
- Update spec

* Sat May 23 2009 Slava Dubrovskiy <dubrsl@altlinux.ru> 2.4-alt1
- New version
- Add russian translation
- Update spec

* Thu May 14 2009 Slava Dubrovskiy <dubrsl@altlinux.org> 2.3-alt1
- New version
- Rename package to byobu

* Tue May 13 2009 Slava Dubrovskiy <dubrsl@altlinux.org> 1.54-alt1
- New version
- Relocate scripts from /var/lib/%name to %_datadir/%name/bin
- Update License

* Tue Apr 28 2009 Slava Dubrovskiy <dubrsl@altlinux.org> 1.51-alt1
- New version

* Tue Apr 28 2009 Slava Dubrovskiy <dubrsl@altlinux.ru> 1.44-alt1
- Build for ALT
