# hey Emacs, its -*- mode: rpm-spec; coding: cp1251; -*-

## Things users may want to change
#
# User (and group) name under which the Tor daemon runs
%define toruser _tor

# Root directory for chrooted environment, must not be
# same as real system root.
%define _tor_root %_localstatedir/%name

Name: tor
Version: 0.4.9.18
Release: alt1

Summary: Anonymizing overlay network for TCP (The onion router)
Group: System/Servers
License: BSD-3-Clause
Url: https://tor.eff.org/
VCS: https://gitlab.torproject.org/tpo/core/tor

Source0: http://tor.eff.org/dist/%name-%version.tar
Source1: %name.init
Source2: %name.systemd.service
Source3: %name.tmpfiles

BuildRequires: asciidoc-a2x libcap-devel libevent-devel liblzma-devel libseccomp-devel libssl-devel libsystemd-devel libzstd-devel zlib-devel

%ifarch %ix86 x86_64 aarch64
BuildRequires: libseccomp-devel
%endif

%description
Tor is a connection-based low-latency anonymous communication system.
This package provides the "tor" program, which serves as both a client
and a relay node.

Applications connect to the local Tor proxy using the SOCKS
protocol. The local proxy chooses a path through a set of relays, in
which each relay knows its predecessor and successor, but no
others. Traffic flowing down the circuit is unwrapped by a symmetric
key at each relay, which reveals the downstream relay.

Warnings: Tor does no protocol cleaning.  That means there is a danger
that application protocols and associated programs can be induced to
reveal information about the initiator. Tor depends on Privoxy and
similar protocol cleaners to solve this problem. This is alpha code,
and is even more likely than released code to have anonymity-spoiling
bugs. The present network is very small -- this further reduces the
strength of the anonymity provided. Tor is not presently suitable
for high-stakes anonymity.

%prep
%setup

# Set default configuration values
sed -i 's:^#Log notice file.*:Log notice file %_var/log/%name/%name.log:' src/config/torrc.sample.in
sed -i 's:^#DataDirectory.*:DataDirectory %_var/cache/%name:' src/config/torrc.sample.in

%build
%autoreconf

%configure --with-tor-user=%{toruser} --with-tor-group=%{toruser} --localstatedir=/var
%make_build

%install
%makeinstall_std

cp README.md README
install -pD -m755 %SOURCE1 %buildroot/%_initdir/%name
mv %buildroot/%_sysconfdir/%name/torrc.sample %buildroot/%_sysconfdir/%name/torrc
mkdir -p %buildroot%_tor_root
mkdir -p %buildroot%_var/{cache/%name,log/%name,}
mkdir -p %buildroot/run/%name
mkdir -p %buildroot%_tmpfilesdir

install -D -p -m 0644 %SOURCE2 %buildroot/%_unitdir/%{name}.service
sed 's/@TOR_USER@/%toruser/g' %SOURCE3 > %buildroot%_tmpfilesdir/%name.conf

mkdir -p %buildroot%_sysconfdir/logrotate.d
cat >%buildroot%_sysconfdir/logrotate.d/%name <<'__EOF__'
%_var/log/%name/*log {
	weekly
	rotate 5
	compress
	missingok
	notifempty
	sharedscripts
	postrotate
		if %_sbindir/sd_booted; then
			if %_bindir/systemctl is-active --quiet %name.service; then
				%_bindir/systemctl reload %name.service
			else
				# systemctl returns 3 when the service is not running.
				test "$?" -eq 3
			fi
		else
			%_initdir/%name condreload >/dev/null
		fi
	endscript
}
__EOF__

# Chroot config
#mkdir -p %buildroot%_tor_root{/lib,%_var/{nis,yp/binding,log},%_sysconfdir/%name}

%pre
/usr/sbin/groupadd -r -f %toruser
/usr/sbin/useradd -r -g %toruser -d %_tor_root -s /dev/null -c 'Tor user' %toruser >/dev/null 2>&1 ||:
if [ $1 -gt 1 ]; then
	chown %toruser:auth /etc/tcb/%toruser
	/usr/sbin/usermod -d %_tor_root %toruser
fi

%post
#%_sysconfdir/chroot.d/%name.all force
%post_service %name

%preun
%preun_service %name

#if [ $1 = 0 ]; then
#	rm -f %_tor_root/lib/* %_tor_root/var/yp/binding/*
#fi

%define docdir %_docdir/%name

%files
%dir %_sysconfdir/%name
%config(noreplace) %_sysconfdir/%name/torrc
%config %_sysconfdir/logrotate.d/%name
%{_unitdir}/%{name}.service
%_bindir/tor
%_bindir/tor-print-ed-signing-cert
# torify is moved to torsocks package to avoid automatic dependency on it
%exclude %_bindir/torify
%_bindir/tor-resolve
%_bindir/tor-gencert
%_man1dir/*.1.*
%_initdir/%name
%_tmpfilesdir/%name.conf
%dir %_datadir/%name
%_datadir/%name/geoip
%_datadir/%name/geoip6
%doc README LICENSE ChangeLog INSTALL doc/HACKING
%dir %docdir
%docdir/*.html

%defattr(640,root,%toruser,2710)
%_tor_root
%defattr(640,root,%toruser,3770)
%_var/log/%name
%defattr(640,root,%toruser,2730)
/run/%name
%defattr(640,%toruser,%toruser,2700)
%_var/cache/%name

%changelog
* Sat Dec 05 2026 Anton Farygin <rider@altlinux.org> 0.4.9.18-alt1
- 0.4.9.17 -> 0.4.9.18
- fixed log reopening after rotation under systemd (Closes: #61737)

* Mon Nov 23 2026 Anton Farygin <rider@altlinux.org> 0.4.9.17-alt1
- 0.4.9.15 -> 0.4.9.17

* Thu Oct 29 2026 Anton Farygin <rider@altlinux.org> 0.4.9.15-alt1
- 0.4.9.14 -> 0.4.9.15

* Fri Oct 09 2026 Anton Farygin <rider@altlinux.org> 0.4.9.14-alt1
- 0.4.9.13 -> 0.4.9.14

* Thu Oct 01 2026 Anton Farygin <rider@altlinux.org> 0.4.9.13-alt1
- 0.4.9.12 -> 0.4.9.13

* Sun Sep 13 2026 Anton Farygin <rider@altlinux.org> 0.4.9.12-alt1
- 0.4.9.11 -> 0.4.9.12

* Sat Jun 27 2026 Anton Farygin <rider@altlinux.org> 0.4.9.11-alt1
- 0.4.9.9 -> 0.4.9.11
- removed obsoleted Group option from unit file (Closes: #59572)

* Fri Jun 05 2026 Anton Farygin <rider@altlinux.org> 0.4.9.9-alt1
- 0.4.9.8 -> 0.4.9.9

* Tue May 19 2026 Anton Farygin <rider@altlinux.org> 0.4.9.8-alt1
- 0.4.9.6 -> 0.4.9.8

* Sun Apr 26 2026 Anton Farygin <rider@altlinux.org> 0.4.9.6-alt1
- 0.4.9.5 -> 0.4.9.6

* Tue Feb 24 2026 Anton Farygin <rider@altlinux.org> 0.4.9.5-alt1
- 0.4.8.22 -> 0.4.9.5

* Thu Feb 05 2026 Anton Farygin <rider@altlinux.org> 0.4.8.22-alt1
- 0.4.8.21 -> 0.4.8.22

* Mon Dec 08 2025 Anton Farygin <rider@altlinux.org> 0.4.8.21-alt1
- 0.4.8.6 -> 0.4.8.21

* Tue Sep 19 2023 Vladimir Didenko <cow@altlinux.ru> 0.4.8.6-alt1
- new version

* Thu Aug 31 2023 Vladimir Didenko <cow@altlinux.ru> 0.4.8.5-alt1
- new version

* Thu Aug 24 2023 Vladimir Didenko <cow@altlinux.ru> 0.4.8.4-alt1
- new version

* Thu Jul 27 2023 Vladimir Didenko <cow@altlinux.ru> 0.4.7.14-alt1
- new version

* Thu Jan 12 2023 Vladimir Didenko <cow@altlinux.ru> 0.4.7.13-alt1
- new version (fixes: TROVE-2022-002)

* Tue Dec 6 2022 Vladimir Didenko <cow@altlinux.ru> 0.4.7.12-alt1
- new version

* Thu Nov 10 2022 Vladimir Didenko <cow@altlinux.ru> 0.4.7.11-alt1
- new version

* Fri Aug 12 2022 Vladimir Didenko <cow@altlinux.ru> 0.4.7.10-alt1
- new version

* Sat Jun 18 2022 Hihin Ruslan <ruslandh@altlinux.ru> 0.4.7.8-alt1
- Update version
- CVE-2021-3838

* Wed Apr 27 2022 Vladimir Didenko <cow@altlinux.ru> 0.4.7.7-alt1
- new version
- use SOURCE_DATE_EPOCH variable from the build environment
- remove ubt macro (it is empty now)

* Mon Apr 18 2022 Hihin Ruslan <ruslandh@altlinux.ru> 0.4.7.6-alt0.rc
- fix tor.service and spec

* Mon Apr 18 2022 Hihin Ruslan <ruslandh@altlinux.ru> 0.4.7.6-alt0.git_616c06c0b2
- Develop version

* Thu Feb 10 2022 Vladimir Didenko <cow@altlinux.ru> 0.4.6.10-alt1
- new version

* Thu Dec 16 2021 Vladimir Didenko <cow@altlinux.ru> 0.4.6.9-alt1
- new version

* Thu Oct 26 2021 Vladimir Didenko <cow@altlinux.ru> 0.4.6.8-alt1
- new version

* Wed Aug 18 2021 Vladimir Didenko <cow@altlinux.ru> 0.4.6.7-alt1
- new version (fixes CVE-2021-38385)

* Tue Jun 15 2021 Vladimir Didenko <cow@altlinux.ru> 0.4.6.5-alt1
- new version (fixes CVE-2021-34548, CVE-2021-34549, CVE-2021-34550)

* Wed May 12 2021 Vladimir Didenko <cow@altlinux.ru> 0.4.5.8-alt1
- new version

* Tue Mar 16 2021 Vladimir Didenko <cow@altlinux.ru> 0.4.5.7-alt1
- new version (fixes CVE-2021-28089, CVE-2021-28090)

* Tue Feb 16 2021 Vladimir Didenko <cow@altlinux.ru> 0.4.5.6-alt1
- new version

* Thu Feb 4 2021 Vladimir Didenko <cow@altlinux.ru> 0.4.4.7-alt1
- new version

* Sat Nov 28 2020 Vladimir D. Seleznev <vseleznv@altlinux.org> 0.4.4.6-alt2
- fix SysVinit service startup: place pidfile to /run/tor

* Fri Nov 13 2020 Vladimir Didenko <cow@altlinux.ru> 0.4.4.6-alt1
- new version (fixes TROVE-2020-005)

* Fri Sep 18 2020 Vladimir Didenko <cow@altlinux.ru> 0.4.4.5-alt1
- new version

* Thu Jul 9 2020 Vladimir Didenko <cow@altlinux.ru> 0.4.3.6-alt1
- new version (fixes CVE-2020-15572)

* Fri May 15 2020 Vladimir Didenko <cow@altlinux.ru> 0.4.3.5-alt1
- new version

* Wed Mar 18 2020 Vladimir Didenko <cow@altlinux.ru> 0.4.2.7-alt1
- new version (fixes CVE-2020-10592)

* Sat Feb 22 2020 Vladimir D. Seleznev <vseleznv@altlinux.org> 0.4.2.6-alt2
- build against libcap, libsystemd, liblzma and libzstd
- build against libseccomp on ix86, x86_64 and aarch64
- spec:
  + update license field according to SPDX format
  + remove packager field

* Thu Jan 30 2020 Vladimir Didenko <cow@altlinux.ru> 0.4.2.6-alt1
- new version

* Tue Dec 10 2019 Vladimir Didenko <cow@altlinux.ru> 0.4.2.5-alt1
- new version
- fix license name

* Thu Sep 19 2019 Vladimir Didenko <cow@altlinux.ru> 0.4.1.6-alt1
- new version

* Thu Sep 5 2019 Vladimir Didenko <cow@altlinux.ru> 0.4.1.5-alt1
- new version

* Mon May 6 2019 Vladimir Didenko <cow@altlinux.ru> 0.4.0.5-alt1
- new version

* Fri Feb 22 2019 Vladimir Didenko <cow@altlinux.ru> 0.3.5.8-alt1
- new version (fixes: CVE-2019-8955)

* Wed Jan 9 2019 Vladimir Didenko <cow@altlinux.ru> 0.3.5.7-alt1
- new version

* Fri Nov 23 2018 Vladimir Didenko <cow@altlinux.ru> 0.3.4.9-alt1
- new version

* Tue Sep 11 2018 Vladimir Didenko <cow@altlinux.ru> 0.3.4.8-alt1
- new version
- get rid of ubt macros

* Thu Aug 30 2018 Grigory Ustinov <grenka@altlinux.org> 0.3.3.9-alt1.S1.1
- NMU: Rebuild with new openssl 1.1.0.

* Mon Jul 16 2018 Vladimir Didenko <cow@altlinux.ru> 0.3.3.9-alt1
- new version

* Wed May 23 2018 Vladimir Didenko <cow@altlinux.ru> 0.3.3.6-alt1
- new version

* Tue Mar 13 2018 Vladimir Didenko <cow@altlinux.ru> 0.3.2.10-alt1
- new version (Fixes: CVE-2018-0491)

* Fri Jan 26 2018 Vladimir D. Seleznev <vseleznv@altlinux.org> 0.3.2.9-alt2
- add tmpfiles.d conf (fix service startup)

* Fri Jan 12 2018 Vladimir Didenko <cow@altlinux.ru> 0.3.2.9-alt1
- new version

* Fri Dec 1 2017 Vladimir Didenko <cow@altlinux.ru> 0.3.1.9-alt1
- new version (Fixes: CVE-2017-8819, CVE-2017-8820, CVE-2017-8821,
CVE-2017-8822, CVE-2017-8823)

* Fri Oct 27 2017 Vladimir Didenko <cow@altlinux.ru> 0.3.1.8-alt1
- new version

* Mon Sep 18 2017 Vladimir Didenko <cow@altlinux.ru> 0.3.1.7-alt1
- new version (Fixes: CVE-2017-0380)

* Wed Aug 2 2017 Vladimir Didenko <cow@altlinux.ru> 0.3.0.10-alt1
- new version

* Fri Jun 30 2017 Vladimir Didenko <cow@altlinux.ru> 0.3.0.9-alt1
- new version (Fixes: CVE-2017-0377)

* Thu Jun 8 2017 Vladimir Didenko <cow@altlinux.ru> 0.3.0.8-alt1
- new version

* Tue May 16 2017 Vladimir Didenko <cow@altlinux.ru> 0.3.0.7-alt1
- new version

* Fri Apr 28 2017 Vladimir Didenko <cow@altlinux.ru> 0.3.0.6-alt1
- new version

* Mon Mar 6 2017 Vladimir Didenko <cow@altlinux.ru> 0.2.9.10-alt1
- new version

* Tue Jan 24 2017 Vladimir Didenko <cow@altlinux.ru> 0.2.9.9-alt1
- new version

* Tue Dec 20 2016 Vladimir Didenko <cow@altlinux.ru> 0.2.9.8-alt1
- new version

* Fri Dec 09 2016 Anton Farygin <rider@altlinux.ru> 0.2.8.11-alt1
- new version
- %%ubt macros added for easy backporting to stable branches

* Fri Dec 2 2016 Vladimir Didenko <cow@altlinux.ru> 0.2.8.10-alt1
- new version

* Tue Oct 18 2016 Vladimir Didenko <cow@altlinux.ru> 0.2.8.9-alt1
- new version that fixes security issue (closes: #32634)

* Tue Oct 4 2016 Vladimir Didenko <cow@altlinux.ru> 0.2.8.8-alt1
- new version

* Thu Aug 4 2016 Vladimir Didenko <cow@altlinux.ru> 0.2.8.6-alt3
- don't run unit tests (requires IPv6 support)

* Thu Aug 4 2016 Vladimir Didenko <cow@altlinux.ru> 0.2.8.6-alt2
- print log of failed test

* Wed Aug 3 2016 Vladimir Didenko <cow@altlinux.ru> 0.2.8.6-alt1
- new version

* Tue Dec 15 2015 Vladimir Didenko <cow@altlinux.ru> 0.2.7.6-alt2
- add sticky bit on log directory

* Mon Dec 14 2015 Vladimir Didenko <cow@altlinux.ru> 0.2.7.6-alt1
- new version

* Mon Jul 13 2015 Vladimir Didenko <cow@altlinux.ru> 0.2.6.10-alt1
- new version

* Fri Jun 12 2015 Vladimir Didenko <cow@altlinux.ru> 0.2.6.9-alt1
- new version

* Thu Apr 9 2015 Vladimir Didenko <cow@altlinux.ru> 0.2.5.12-alt1
- new version

* Wed Mar 25 2015 Vladimir Didenko <cow@altlinux.ru> 0.2.5.11-alt1
- new version

* Wed Dec 24 2014 Vladimir Didenko <cow@altlinux.ru> 0.2.5.10-alt2
- don't pack torify (moved to torsocks package)

* Fri Dec 05 2014 Vladimir Didenko <cow@altlinux.ru> 0.2.5.10-alt1
- new version
- systemd support

* Mon Oct 07 2013 Anton Farygin <rider@altlinux.ru> 0.2.3.25-alt1
- new version

* Fri Jun 24 2011 Dmitry V. Levin <ldv@altlinux.org> 0.2.1.30-alt1
- Blindly updated 0.2.1.30 (fixes numerous bugs including CVE-2011-0427).
- Updated build dependencies.

* Tue Dec 07 2010 Mykola Grechukh <gns@altlinux.ru> 0.2.1.27-alt2
- new version. Rebuilt with openssl-1.0b

* Fri Sep 24 2010 Mykola Grechukh <gns@altlinux.ru> 0.2.1.26-alt2
- added torify

* Wed Jun 09 2010 Mykola Grechukh <gns@altlinux.ru> 0.2.1.26-alt1
- updated to 0.2.1.26

* Tue Jun 30 2009 Sviatoslav Sviridov <svd@altlinux.ru> 0.2.0.35-alt2
- Added directory /usr/share/tor to file list

* Mon Jun 29 2009 Sviatoslav Sviridov <svd@altlinux.ru> 0.2.0.35-alt1
- Updated to 0.2.0.35
- Packaged files:
  + /usr/bin/tor-gencert
  + /usr/share/tor/geoip

* Wed Sep 10 2008 Sviatoslav Sviridov <svd@altlinux.ru> 0.2.0.31-alt1
- Updated to 0.2.0.31

* Sun Sep 02 2007 Sviatoslav Sviridov <svd@altlinux.ru> 0.1.2.17-alt1
- Updated to 0.1.2.17

* Thu Aug 09 2007 Sviatoslav Sviridov <svd@altlinux.ru> 0.1.2.16-alt1
- Updated to 0.1.2.16
  + Major security fixes: close immediately after missing authentication
    on control port; do not allow multiple authentication attempts.

* Tue Jul 24 2007 Sviatoslav Sviridov <svd@altlinux.ru> 0.1.2.15-alt1
- Updated to 0.1.2.15

* Sun May 27 2007 Sviatoslav Sviridov <svd@altlinux.ru> 0.1.2.14-alt1
- Updated to 0.1.2.14
- Packaged more tor specs

* Sun Dec 17 2006 Sviatoslav Sviridov <svd@altlinux.ru> 0.1.1.26-alt1
- Updated to 0.1.1.26

* Sun Dec 10 2006 Sviatoslav Sviridov <svd@altlinux.ru> 0.1.1.25-alt1
- Updated to 0.1.1.25

* Tue Oct 10 2006 Sviatoslav Sviridov <svd@altlinux.ru> 0.1.1.24-alt1
- Updated to 0.1.1.24
- Removed doc files (disappeared in upstream): doc/CLIENTS, doc/FAQ,
  doc/tor-doc.css, doc/tor-doc.html

* Wed May 24 2006 Sviatoslav Sviridov <svd@altlinux.ru> 0.1.1.20-alt1
- Updated to 0.1.1.20 (first stable release of the 0.1.1.x branch)

* Sun Feb 19 2006 Sviatoslav Sviridov <svd@altlinux.ru> 0.1.0.17-alt1
- Updated to 0.1.0.17

* Wed Jan 04 2006 Sviatoslav Sviridov <svd@altlinux.ru> 0.1.0.16-alt1
- Updated to 0.1.0.16

* Mon Oct 10 2005 Sviatoslav Sviridov <svd@altlinux.ru> 0.1.0.15-alt1
- Updated to 0.1.0.15

* Sat Aug 27 2005 Sviatoslav Sviridov <svd@altlinux.ru> 0.1.0.14-alt1
- Updated to 0.1.0.14

* Wed Jul 13 2005 Sviatoslav Sviridov <svd@altlinux.ru> 0.1.0.11-alt1
- First build for ALT Linux
- Known problems:
  + service is not being chrooted
