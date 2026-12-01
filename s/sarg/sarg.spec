Name: sarg
Version: 2.4.0
Release: alt1

Summary: Squid Analysis Report Generator

License: GPL-2.0-or-later
Group: Monitoring
URL: https://sourceforge.net/projects/sarg/
# Source-url: https://downloads.sourceforge.net/project/sarg/sarg/sarg-%version/sarg-%version.tar.gz
Source: %name-%version.tar

Patch0: 0002-fix-build-errors.patch
Patch1: 0004-fix-format-security.patch
Patch2: 0005-fix-multiple-include-conf.patch
Patch3: 0006-fix-macro-not-defined-and-typo-in-manpage.patch

BuildRequires: gcc gettext-tools libgd-devel libldap-devel libpcre-devel liblzma-devel bzlib-devel zlib-devel pkg-config

%description
Sarg analyzes Squid proxy access logs and generates static HTML reports
about users, IP addresses, transferred bytes, visited sites and times.
It can process logs independently of a running proxy or web server.

%prep
%setup
%patch0 -p1
%patch1 -p1
%patch2 -p1
%patch3 -p1

%build
%configure CPPFLAGS="$(pkg-config --cflags libpcre)" --sysconfdir=%_sysconfdir/%name --disable-sargphp \
    --with-gd --with-ldap --with-pcre --with-liblzma
%make_build

%install
%makeinstall_std
# The optional proxy account-management helper requires local deployment.
rm -f %buildroot%_sysconfdir/%name/user_limit_block
subst "s|#access_log /usr/local/squid/var/logs/access.log|access_log /var/log/squid/access.log|" %buildroot%_sysconfdir/%name/sarg.conf
%find_lang %name

%files -f %name.lang
%doc README ChangeLog CONTRIBUTORS COPYING
%_bindir/%name
%_man1dir/%name.1*
%dir %_sysconfdir/%name
%config(noreplace) %_sysconfdir/%name/%name.conf
%config(noreplace) %_sysconfdir/%name/exclude_codes
%config(noreplace) %_sysconfdir/%name/css.tpl
%_datadir/%name/

%changelog
* Mon Nov 30 2026 Vitaly Lipatov <lav@altlinux.ru> 2.4.0-alt1
- Return to Sisyphus (closes: #40552)

* Wed Oct 08 2008 Roman Savochenko <rom_as@altlinux.ru> 2.2.5-alt2
- Users' groups support limit patch is added.

* Fri Apr 25 2008 Avramenko Andrew <liks@altlinux.ru> 2.2.5-alt1
- New version

* Wed Aug  1 2007 Avramenko Andrew <liks@altlinux.ru> 2.2.3.1-alt1
- New version
- fixed #10028

* Tue Mar 21 2006 Vladimir Lettiev <crux@altlinux.ru> 2.1-alt1
- 2.1

* Thu Mar 16 2006 Vladimir Lettiev <crux@altlinux.ru> 2.0.8-alt2
- fix build with -Wl, --as-needed

* Thu Jun 30 2005 Vladimir Lettiev <crux@altlinux.ru> 2.0.8-alt1
- 2.0.8
- fixed #7236

* Tue Feb 22 2005 Vladimir Lettiev <crux@altlinux.ru> 2.0.2-alt1
- Rebuilt for ALTLinux Sisyphus

* Thu Nov 25 2004 Vladimir Lettiev <crux@gorodmasterov.com> 2.0.2-1mdk
- 2.0.2
