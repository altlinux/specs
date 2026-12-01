Name: needrestart
Version: 3.11.1
Release: alt1

Summary: Restart daemons after library updates

License: GPL-2.0-or-later
Group: System/Configuration/Other
URL: https://github.com/liske/needrestart
# Source-url: https://github.com/liske/needrestart/archive/refs/tags/v%version.tar.gz
Source: %name-%version.tar

BuildArch: noarch

# Optional tools used by restart and Intel microcode hooks.
%add_findreq_skiplist %_sysconfdir/%name/restart.d/* %_libexecdir/%name/iucode-scan-versions
# Application modules are private implementation details, not a Perl API.
%add_findprov_skiplist %perl_vendor_privlib/NeedRestart*
%filter_from_requires /^perl(NeedRestart/d
# ImVirt is optional; upstream falls back to systemd or /proc detection.
%filter_from_requires /^perl(ImVirt.pm)$/d
BuildRequires: perl-devel perl-Module-Find perl-Proc-ProcessTable
BuildRequires: perl-Sort-Naturally perl-TermReadKey perl-libintl gettext

%description
needrestart checks which daemons need to be restarted after library
upgrades. It supports systemd and traditional init services, detects
outdated interpreters, and can report results in batch or Nagios format.

%prep
%setup

%build
%make_build

%install
%makeinstall_std
# Debian integration is not applicable to ALT's apt-rpm.
rm -rf %buildroot%_sysconfdir/apt %buildroot%_sysconfdir/dpkg
rm -f %buildroot%_libexecdir/%name/apt-pinvoke
rm -f %buildroot%_libexecdir/%name/dpkg-status
rm -f %buildroot%perl_vendor_privlib/NeedRestart/UI/Debconf.pm
install -pDm644 man/%name.1 %buildroot%_man1dir/%name.1
%find_lang --all-name %name

%files -f %name.lang
%config(noreplace) %_sysconfdir/%name/
%_sbindir/%name
%_libexecdir/%name/
%perl_vendor_privlib/NeedRestart*
%_datadir/polkit-1/actions/net.fiasko-nw.needrestart.policy
%_man1dir/%name.1.*
%dir %_var/cache/%name
%doc AUTHORS COPYING README* NEWS INSTALL* ChangeLog

%changelog
* Mon Nov 30 2026 Vitaly Lipatov <lav@altlinux.ru> 3.11.1-alt1
- initial build for Sisyphus (closes: #59078)

* Wed May 29 2019 Terechkov Evgenii <evg@altlinux.org> 3.4-alt1
- 3.4-3

* Tue Jul 31 2018 Terechkov Evgenii <evg@altlinux.org> 3.3-alt2
- Make main package arch-dependent due to different Requires (iucode_tool)

* Tue Jul 31 2018 Terechkov Evgenii <evg@altlinux.org> 3.3-alt1
- 3.3

* Fri Mar 30 2018 Terechkov Evgenii <evg@altlinux.org> 3.1-alt1
- 3.1

* Sat Mar  3 2018 Terechkov Evgenii <evg@altlinux.org> 3.0-alt1
- v3.0
- N.B.: package firmware-intel-ucode needed for intel microcode check

* Sat Mar  4 2017 Terechkov Evgenii <evg@altlinux.org> 2.11-alt1
- v2.11-3-g9423e6e

* Sun Nov 20 2016 Terechkov Evgenii <evg@altlinux.org> 2.10-alt4
- v2.10-4-g3a5c39c

* Fri Nov 11 2016 Terechkov Evgenii <evg@altlinux.org> 2.10-alt3
- Fix kernel version detection/reporting

* Fri Nov 11 2016 Terechkov Evgenii <evg@altlinux.org> 2.10-alt2
- Add subpackage with apt hook: %name-list

* Fri Nov 11 2016 Terechkov Evgenii <evg@altlinux.org> 2.10-alt1
- v2.10-1-gf28e5d4

* Fri Oct 14 2016 Terechkov Evgenii <evg@altlinux.org> 2.9-alt1
- 2.9

* Sat Jun 11 2016 Terechkov Evgenii <evg@altlinux.org> 2.8-alt2
- v2.8-4-ge9c29f4

* Fri May 20 2016 Terechkov Evgenii <evg@altlinux.org> 2.8-alt1
- 2.8

* Tue Apr 26 2016 Terechkov Evgenii <evg@altlinux.org> 2.7-alt3
- v2.7-7-g65c981d

* Tue Mar  8 2016 Terechkov Evgenii <evg@altlinux.org> 2.7-alt2
- Fix mail/dbus notifications

* Mon Mar  7 2016 Terechkov Evgenii <evg@altlinux.org> 2.7-alt1
- Initial build for ALT Linux Sisyphus
