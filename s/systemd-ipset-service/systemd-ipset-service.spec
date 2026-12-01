Name: systemd-ipset-service
Version: 20160518
Release: alt1

Summary: Systemd service for saving and restoring IP sets

License: MIT
Group: System/Configuration/Other
URL: https://github.com/BroHui/systemd-ipset-service
# No upstream tags or releases; snapshot of 2016-05-18.
# Source-url: https://github.com/BroHui/systemd-ipset-service/archive/b1398711199f33f580731bb1aa042150abb346b6.tar.gz
Source: %name-%version.tar
Patch: alt-libexec.patch
Patch1: restore-errors.patch

BuildArch: noarch

%description
A systemd service to restore IP sets before iptables starts and optionally
save them when stopping. The configuration is stored in /etc/ipset/ipset.

%prep
%setup
%patch -p1
%patch1 -p1

%check
bash -n ipset.start-stop

%install
install -Dpm755 ipset.start-stop %buildroot%_libexecdir/ipset/ipset.start-stop
install -Dpm644 ipset.service %buildroot%_unitdir/ipset.service
install -dm700 %buildroot%_sysconfdir/ipset

%post
%post_systemd_postponed ipset

%preun
%preun_systemd ipset

%files
%doc LICENSE README.md
%_libexecdir/ipset/
%_unitdir/ipset.service
%attr(0700,root,root) %dir %_sysconfdir/ipset

%changelog
* Mon Nov 30 2026 Vitaly Lipatov <lav@altlinux.ru> 20160518-alt1
- initial build for Sisyphus (closes: #42717)

