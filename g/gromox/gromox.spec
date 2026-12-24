%define php_extension mapi
%define php_branch 8.4

Name: gromox
Version: 3.15
Release: alt1
ExcludeArch: %ix86

Summary: Groupware server with MAPI/HTTP, EWS, IMAP and POP3 support

License: AGPL-3.0-or-later AND GPL-2.0-only AND GPL-3.0-or-later
Group: Networking/Mail
URL: https://grommunio.com/
# Source-url: https://github.com/grommunio/gromox/archive/refs/tags/gromox-%version.tar.gz
Source: %name-%version.tar
Source1: http.cfg
Source2: gromox.cfg
Source3: sysusers-gromox.conf
Source4: README.ALT.md
Source5: README.ALT.ru.md
Source6: mapi.params
Patch: fix-http-gss-without-tls.patch

BuildRequires(pre): rpm-build-php rpm-build-php%php_branch-version
BuildRequires: gcc-c++ libtool autoconf automake pkg-config
BuildRequires: libmariadb-devel php%php_branch-devel
# Required by the installed migration helper and RPM Perl dependency analysis.
BuildRequires: perl(JSON/PP.pm)
BuildRequires: pkgconfig(fmt) >= 8
BuildRequires: pkgconfig(icu-uc)
BuildRequires: pkgconfig(jsoncpp) >= 1.4.0
BuildRequires: pkgconfig(krb5-gssapi)
BuildRequires: pkgconfig(libHX) >= 4.28
BuildRequires: pkgconfig(libcrypto) pkgconfig(libssl)
BuildRequires: pkgconfig(libcurl) pkgconfig(libesedb)
# The optional OXM importer is omitted by operator decision (libolecf absent).
BuildRequires: pkgconfig(libpff) pkgconfig(ldap)
BuildRequires: pkgconfig(libxml-2.0) pkgconfig(libxxhash)
BuildRequires: pkgconfig(libzstd) pkgconfig(sqlite3)
BuildRequires: pkgconfig(tinyxml2) >= 8
BuildRequires: pkgconfig(wmime) >= 1
BuildRequires: pkgconfig(zlib) pkgconfig(pam) pkgconfig(libcares)

# Dynamically loaded iconv data; explicit dependency approved in gromox-2-2.
Requires: glibc-gconv-modules

%description
Gromox is the central groupware server component of grommunio. It provides
MAPI/HTTP, RPC/HTTP, EWS, Autodiscover, IMAP, POP3, local mail delivery,
mailbox storage services, migration tools and a PHP MAPI extension.

%prep
%setup
%patch -p1

%build
%autoreconf
%configure --localstatedir=%_var --with-php=/usr/bin/php-config%php_branch --with-unitdir=%_unitdir
# These required authentication paths must never disappear through autodetection.
grep -q '^#define HAVE_GSSAPI 1' config.h
grep -q '^#define HAVE_SECURITY_PAM_MODULES_H 1' config.h
%make_build V=1 PHP_LDFLAGS="-Wl,--no-as-needed -lphp-$(/usr/bin/php-config%php_branch --version) -Wl,--as-needed"

%install
%makeinstall_std PHP_LDFLAGS="-Wl,--no-as-needed -lphp-$(/usr/bin/php-config%php_branch --version) -Wl,--as-needed" phpinidir=%php_extconf/mapi
mv %buildroot%php_extconf/mapi/mapi.ini %buildroot%php_extconf/mapi/config
install -m 0644 %SOURCE6 %buildroot%php_extconf/mapi/params
install -D -m 0644 %SOURCE1 %buildroot%_sysconfdir/%name/http.cfg
install -m 0644 %SOURCE2 %buildroot%_sysconfdir/%name/gromox.cfg
cp %SOURCE4 %SOURCE5 .
mkdir -p %buildroot/var/lib/gromox/{domain,user,queue/{mess,save,cache,timer}}
mkdir -p %buildroot/var/log/gromox
find %buildroot -name '*.la' -delete
# Internal libraries have no public development interface.
rm -f %buildroot%_libdir/libgromox*.so %buildroot%_libdir/libgx*.so

%check
%make_build check V=1 PHP_LDFLAGS="-Wl,--no-as-needed -lphp-$(/usr/bin/php-config%php_branch --version) -Wl,--as-needed"

%pre
%sysusers_create_package %name %SOURCE3

%post
%php_extension_postin
%post_systemd_postponed gromox-http
%post_systemd_postponed gromox-imap
%post_systemd_postponed gromox-pop3
%post_systemd_postponed gromox-midb
%post_systemd_postponed gromox-zcore
%post_systemd_postponed gromox-delivery
%post_systemd_postponed gromox-delivery-queue
%post_systemd_postponed gromox-event
%post_systemd_postponed gromox-istore
%post_systemd_postponed gromox-snapshot
%post_systemd_postponed gromox-cleaner

%preun
%php_extension_preun
%preun_systemd gromox-http
%preun_systemd gromox-imap
%preun_systemd gromox-pop3
%preun_systemd gromox-midb
%preun_systemd gromox-zcore
%preun_systemd gromox-delivery
%preun_systemd gromox-delivery-queue
%preun_systemd gromox-event
%preun_systemd gromox-istore
%preun_systemd gromox-snapshot
%preun_systemd gromox-cleaner

%files
%attr(0755,root,gromoxcf) %dir %_sysconfdir/%name
%config(noreplace) %_sysconfdir/%name/gromox.cfg
%config(noreplace) %_sysconfdir/%name/http.cfg
%_sbindir/gromox-*
%_libdir/libgromox*.so.*
%_libdir/libgx*.so.*
%_libdir/security/pam_gromox.so
%_libdir/php/*
%php_extconf/mapi
%_libexecdir/%name
%_datadir/%name
%_mandir/man*/*
%_sysusersdir/sysusers-gromox.conf
%_tmpfilesdir/tmpfiles-gromox.conf
%_unitdir/gromox-*
%attr(0770,gromox,gromox) %dir /var/lib/gromox
%attr(0770,gromox,gromox) /var/lib/gromox/domain
%attr(0770,gromox,gromox) /var/lib/gromox/user
%attr(0770,gromox,gromox) /var/lib/gromox/queue
%attr(0770,gromox,gromox) %dir /var/log/gromox
%doc README.rst doc/changelog.rst README.ALT.md README.ALT.ru.md

%changelog
* Tue Dec 22 2026 Vitaly Lipatov <lav@altlinux.ru> 3.15-alt1
- new version 3.15
- added BuildRequires: pkgconfig(icu-uc) for Unicode case folding

* Tue Dec 15 2026 Vitaly Lipatov <lav@altlinux.ru> 3.14-alt1
- initial build for Sisyphus
- exclude i586 due to incompatible time_t types.
