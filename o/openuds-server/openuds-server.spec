%add_python3_lib_path %_datadir/openuds
%allow_python3_import_path %_datadir/openuds
%add_findreq_skiplist %_datadir/openuds/uds/transports/*/scripts/windows/* %_datadir/openuds/uds/transports/*/scripts/macosx/*
%add_python3_req_skip uds.forward
%add_python3_req_skip uds.tunnel
%filter_from_provides /^python3(manage)/d
%filter_from_provides /^python3(server)/d
%filter_from_provides /^python3(server\.settings)/d
%filter_from_provides /^python3(server\.urls)/d
%filter_from_provides /^python3(server\.wsgi)/d

%def_with check

Name: openuds-server
Version: 4.0.0
Release: alt10
Summary: Universal Desktop Services (UDS) Broker
License: BSD-3-Clause and MIT and Apache-2.0
Group: Networking/Remote access
URL: https://github.com/dkmstr/openuds
AutoReqProv: yes, nopython
Source0: %name-%version.tar

Source2: openuds_tunnel_register
Source10: openuds-httpd.conf
Source11: openuds-httpd-ssl.conf
Source12: openuds.logrotate
Source13: openuds-nginx-sites.conf
Source15: openuds-taskmanager.service
Source16: openuds-web.service
Source17: openuds-tmpfile.conf

BuildRequires(pre): rpm-macros-systemd
Requires: python3-module-django >= 5.0
Requires: python3-module-django-dbbackend-mysql >= 5.0
Requires: python3-module-django-dbbackend-sqlite3 >= 5.0
Requires: python3-module-pylibmc
Requires: openssl
Requires: logrotate
Requires: libpango
Requires: libxmlsec1-openssl
Requires: openuds-installers

Conflicts: openuds-tunnel openuds-guacamole-tunnel
BuildArch: noarch
BuildRequires(pre): rpm-build-python3
BuildRequires(pre): webserver-common rpm-build-webserver-common rpm-macros-apache2
BuildRequires: python3-module-django

%if_with check
BuildRequires: python3-module-pytest
BuildRequires: python3-module-pytest-django
BuildRequires: python3-module-bitarray
BuildRequires: python3-module-numpy
BuildRequires: python3-module-html5lib
BuildRequires: python3-module-cryptography
BuildRequires: python3-module-saml
BuildRequires: python3-module-six
BuildRequires: python3-module-dns
BuildRequires: python3-module-lxml
BuildRequires: python3-module-ovirt-engine-sdk
BuildRequires: python3-module-pycurl
BuildRequires: python3-module-matplotlib
BuildRequires: python3-module-django-dbbackend-sqlite3
BuildRequires: python3-module-mysqlclient
BuildRequires: python3-module-ldap
BuildRequires: python3-module-paramiko
BuildRequires: python3-module-openssl
BuildRequires: python3-module-pyrad
BuildRequires: python3-module-defusedxml
BuildRequires: python3-module-dateutil
BuildRequires: python3-module-requests
BuildRequires: python3-module-weasyprint
BuildRequires: python3-module-webencodings
BuildRequires: python3-module-ipython
BuildRequires: python3-module-pyvmomi
BuildRequires: python3-module-XenAPI
BuildRequires: python3-module-jwt
BuildRequires: python3-module-pylibmc
BuildRequires: python3-module-gunicorn
BuildRequires: python3-module-winrm
BuildRequires: python3-module-whitenoise
BuildRequires: python3-module-setproctitle
BuildRequires: python3-module-openpyxl
BuildRequires: python3-module-boto3
BuildRequires: python3-module-uvicorn
BuildRequires: python3-module-pandas
BuildRequires: python3-module-xxhash
BuildRequires: python3-module-psutil
BuildRequires: python3-module-yaml
BuildRequires: python3-module-pyotp
BuildRequires: python3-module-qrcode
BuildRequires: python3-module-aiohttp
BuildRequires: python3-module-uvloop
BuildRequires: python3-module-argon2-cffi
BuildRequires: python3-module-certifi
BuildRequires: python3-module-aiosmtpd
BuildRequires: libpango
BuildRequires: libxmlsec1-openssl
BuildRequires: fonts-ttf-roboto
%endif

%description
OpenUDS (Universal Desktop Services) is a multiplatform connection broker for:
- VDI: Windows and Linux virtual desktops administration and deployment
- App virtualization
- Desktop services consolidation

This package provides the required components
to allow this machine to work as UDS Broker.


%package apache2
Group: Networking/WWW
BuildArch: noarch
Summary: apache2 configs for %name
Requires: %name = %version-%release
Requires: apache2-httpd-prefork-like
Requires: apache2-base
Requires: apache2-mod_wsgi-py3

%description apache2
%summary

%package nginx
Group: Networking/WWW
BuildArch: noarch
Summary: nginx configs for %name
Requires: %name = %version-%release
Requires: nginx
Requires: python3-module-gunicorn
Requires: cert-sh-functions

%description nginx
%summary

%prep
%setup

sed -i 's|#!/usr/bin/env python3|#!/usr/bin/python3|' \
    $(find . -name '*.py')

%build
# Compile localization files
django-admin compilemessages
#find src/uds/locale -name \*.po -delete

%install

mkdir -p %buildroot{%_datadir,%_logdir,%_sysconfdir,%_sharedstatedir}/openuds
cp -r src/* %buildroot%_datadir/openuds/
mkdir -p %buildroot%_datadir/openuds/uds/static/clients
mkdir -p %buildroot%_datadir/openuds/uds/osmanagers/WindowsOsManager/files
mv %buildroot%_datadir/openuds/server/settings.py.sample %buildroot%_sysconfdir/openuds/settings.py
ln -r -s %buildroot%_logdir/openuds %buildroot%_datadir/openuds/log
ln -r -s %buildroot%_sysconfdir/openuds/settings.py %buildroot%_datadir/openuds/server/settings.py
# Script for register openuds tunnel
install -p -D -m 755 %SOURCE2 %buildroot%_bindir/openuds_tunnel_register
sed -i "s|version = '0.0.0'|version = '%version'|" %buildroot%_bindir/openuds_tunnel_register
# drop httpd-conf snippet
install -p -D -m 644 %SOURCE10 %buildroot%apache2_sites_available/openuds.conf
install -p -D -m 644 %SOURCE11 %buildroot%apache2_sites_available/openuds-ssl.conf
mkdir -p %buildroot%apache2_sites_enabled
touch %buildroot%apache2_sites_enabled/openuds.conf
install -p -D -m 644 %SOURCE12 %buildroot%_logrotatedir/openuds-server
install -p -D -m 644 %SOURCE13 %buildroot%_sysconfdir/nginx/sites-available.d/openuds.conf
mkdir -p %buildroot%_sysconfdir/nginx/sites-enabled.d
touch %buildroot%_sysconfdir/nginx/sites-enabled.d/openuds.conf
install -p -D -m 644 %SOURCE15 %buildroot%_unitdir/openuds-taskmanager.service
install -p -D -m 644 %SOURCE16 %buildroot%_unitdir/openuds-web.service
install -p -D -m 644 %SOURCE17 %buildroot%_tmpfilesdir/openuds.conf

%check
export PYTHONPATH=$PWD/src
cp src/server/settings.py.sample src/server/settings.py
sed -i '473,557d' src/server/settings.py
sed -i '373,470d' src/server/settings.py
python3 -m pytest

%pre
%_sbindir/groupadd -r -f openuds >/dev/null 2>&1 ||:
%_sbindir/groupadd -r -f _webserver >/dev/null 2>&1 ||:
%_sbindir/useradd -M -r -g openuds -G _webserver -c 'OpenUDS Brocker Daemon' \
        -s /bin/false  -d %_sharedstatedir/openuds openuds >/dev/null 2>&1 ||:

%post
if [ $1 -eq 1 ]; then
# ugly hack to set a unique SECRET_KEY
	sed -i "/^SECRET_KEY.*$/{N;s/^.*$/SECRET_KEY='`openssl rand -hex 10`'/}" %_sysconfdir/openuds/settings.py
fi

%post_systemd_postponed openuds-taskmanager.service

%preun
%preun_systemd openuds-taskmanager.service

%post nginx
%post_systemd_postponed openuds-web.service
# Create SSL certificate for HTTPS server
cert-sh generate nginx-openuds ||:

%preun nginx
%preun_systemd openuds-web.service

%files
%_datadir/openuds
%dir %attr(0750, root, openuds) %_sysconfdir/openuds
%config(noreplace) %attr(0640, root, openuds) %_sysconfdir/openuds/settings.py
%dir %attr(0770, root, openuds) %_sharedstatedir/openuds
%dir %attr(0770, root, openuds) %_logdir/openuds
%config(noreplace) %_logrotatedir/openuds-server
%_unitdir/openuds-taskmanager.service
%_bindir/openuds_tunnel_register

%files apache2
%config(noreplace) %apache2_sites_available/*.conf
%ghost %apache2_sites_enabled/*.conf

%files nginx
%config(noreplace) %_sysconfdir/nginx/sites-available.d/openuds.conf
%ghost %_sysconfdir/nginx/sites-enabled.d/openuds.conf
%_unitdir/openuds-web.service
%_tmpfilesdir/openuds.conf

%changelog
* Tue Dec 29 2026 Alexander Burmatov <thatman@altlinux.org> 4.0.0-alt10
- Url-safe Fernet key derivation + drop DSA case from RDP signer test.

* Fri Oct 02 2026 Alexander Burmatov <thatman@altlinux.org> 4.0.0-alt9
- Fix compatibility with WeasyPrint 70.

* Sat Jul 25 2026 Alexander Burmatov <thatman@altlinux.org> 4.0.0-alt8
- Refactor RestStruct to use inspect.get_annotations for type extraction.

* Fri Dec 12 2025 Alexander Burmatov <thatman@altlinux.org> 4.0.0-alt7
- Fix devel lib (ALT #57072).

* Fri Nov 28 2025 Alexander Burmatov <thatman@altlinux.org> 4.0.0-alt6
- Create _webserver group before useradd.
- Add other PVE version compability.

* Fri Nov 28 2025 Alexander Burmatov <thatman@altlinux.org> 4.0.0-alt5
- Fix deprecated request to PVE 9 (ALT #56944) (thx smasher@).

* Thu Nov 06 2025 Alexander Burmatov <thatman@altlinux.org> 4.0.0-alt4
- Fix persistent sqlite DB.

* Thu Oct 09 2025 Alexander Burmatov <thatman@altlinux.org> 4.0.0-alt3
- Small datetime fix.
- Use hashers from PASSWORD_HASHERS instead of CryptoManager.

* Sat Sep 06 2025 Alexander Burmatov <thatman@altlinux.org> 4.0.0-alt2
- Use aware datetime instead of naive datetime.
- Enable tests.

* Fri Jun 20 2025 Alexander Burmatov <thatman@altlinux.org> 4.0.0-alt1
- v4.0 snapshot 87974bf74577ed359db2a42db8e7829cdf758cbf.

* Fri Jan 31 2025 Alexander Burmatov <thatman@altlinux.org> 3.6.0-alt11
- Replaced session PickleSerializer with Json-bases serializer (custom one).

* Mon Dec 25 2023 Alexander Burmatov <thatman@altlinux.org> 3.6.0-alt10
- Set the correct runtime dir.

* Thu Sep 14 2023 Alexander Burmatov <thatman@altlinux.org> 3.6.0-alt9
- Revert changes related to Migrating to Django 4.

* Wed Sep 13 2023 Alexander Burmatov <thatman@altlinux.org> 3.6.0-alt8
- Migrating to Django 4.
- Fix TypeError for plotting.

* Wed Aug 02 2023 Alexander Burmatov <thatman@altlinux.org> 3.6.0-alt7
- Fixed interaction with the PVE cluster.

* Thu Jul 27 2023 Alexander Burmatov <thatman@altlinux.org> 3.6.0-alt6
- Disable linux actor installers from download page.

* Mon Jul 24 2023 Alexander Burmatov <thatman@altlinux.org> 3.6.0-alt5
- Fixing the cipher for LDAP.

* Mon Jul 10 2023 Alexander Burmatov <thatman@altlinux.org> 3.6.0-alt4
- Some upgrades for 3.6 version.

* Fri Jun 30 2023 Alexander Burmatov <thatman@altlinux.org> 3.6.0-alt3
- Revert 4.0 changes.

* Wed Jun 28 2023 Alexander Burmatov <thatman@altlinux.org> 3.6.0-alt2
- Use min TLS version 1.3.

* Thu May 25 2023 Alexander Burmatov <thatman@altlinux.org> 3.6.0-alt1
- v3.6 snapshot f0587ad1d8f3729e27c96ff7a18df04f4f2b2095

* Wed Feb 08 2023 Alexander Burmatov <thatman@altlinux.org> 3.5.0-alt6
- Add checkbox to enable SSL connection for SPICE (ALT #43646)

* Mon Jan 23 2023 Alexey Shabalin <shaba@altlinux.org> 3.5.0-alt5
- Add openuds_tunnel_register.py to package for easy generate
  and register tunnel token

* Thu Jan 12 2023 Alexey Shabalin <shaba@altlinux.org> 3.5.0-alt4
- Drop download link on legacy python2 windows client

* Wed Dec 21 2022 Alexey Shabalin <shaba@altlinux.org> 3.5.0-alt3
- Merge with upstream/v3.5 branch
- Changed path in HTML5RDP /share -> /var/lib/guacd/share for drive-path and recording-path (ALT #43543)

* Tue Oct 04 2022 Alexey Shabalin <shaba@altlinux.org> 3.5.0-alt2
- Build release-v3.5

* Mon Aug 22 2022 Alexey Shabalin <shaba@altlinux.org> 3.5.0-alt1
- v3.5 snapshot 83394f0d34daf18722923be8d57b35627b330121

* Mon Nov 29 2021 Alexey Shabalin <shaba@altlinux.org> 3.0.0-alt13
- Add link for download python 3.9 client.

* Thu Oct 28 2021 Alexey Shabalin <shaba@altlinux.org> 3.0.0-alt12
- Switch to use macros from rpm-build-systemd for post scripts.

* Wed Oct 27 2021 Alexey Shabalin <shaba@altlinux.org> 3.0.0-alt11
- Add requires openuds-installers (client and actor windows installers).
- Revert "Remove download pages".
- Fix client and actor file name on download page.

* Mon Sep 06 2021 Alexey Shabalin <shaba@altlinux.org> 3.0.0-alt10
- Updated RSA key to 4096 bit in config.

* Wed Aug 18 2021 Alexey Shabalin <shaba@altlinux.org> 3.0.0-alt9
- v3.0 snapshot 51b0cec5365698dffdb9a3a468d52bbba4656ba4

* Fri Jul 09 2021 Alexey Shabalin <shaba@altlinux.org> 3.0.0-alt8
- Fix Russian translation
- Update SECRET_KEY config for install only in %%post

* Wed Jun 23 2021 Andrey Cherepanov <cas@altlinux.org> 3.0.0-alt7.2
- Compile l10n messages using django-admin
- Add Russian language to server config file

* Sat Jun 05 2021 Andrey Cherepanov <cas@altlinux.org> 3.0.0-alt7.1
- NMU: package compiled localization files (ALT #40161)

* Fri Apr 23 2021 Alexey Shabalin <shaba@altlinux.org> 3.0.0-alt7
- Fix create home dir for user openuds

* Thu Apr 22 2021 Alexey Shabalin <shaba@altlinux.org> 3.0.0-alt6
- Switch to local memory from memcached by default in settings.py.
- Fix openuds-web.service for execute gunicorn.py3 for use python3.
- Add conflicts with openuds-tunnel,openuds-guacamole-tunnel.

* Wed Apr 21 2021 Alexey Shabalin <shaba@altlinux.org> 3.0.0-alt5
- Fix typo in nginx config (ALT #39968)

* Wed Apr 14 2021 Mikhail Gordeev <obirvalger@altlinux.org> 3.0.0-alt4
- Remove pages and buttons with downloading clients and actors

* Mon Dec 07 2020 Alexey Shabalin <shaba@altlinux.org> 3.0.0-alt3
- merge with upstream v3.0 branch (b1c43850908c5c207afa5812edc6c1ce46d8ca78)
- update nginx config

* Thu Dec 03 2020 Alexey Shabalin <shaba@altlinux.org> 3.0.0-alt2
- move apache config to apache2 package
- add package with nginx config and service for start django app over gunicorn

* Thu Nov 05 2020 Alexey Shabalin <shaba@altlinux.org> 3.0.0-alt1
- 3.0.0 Release

* Tue Apr 14 2020 Alexey Shabalin <shaba@altlinux.org> 3.0.0-alt0.1.git.d7e30d14
- Initial build for ALT

