Name: seafile-seahub
Version: 13.0.30
Release: alt3
ExcludeArch: %ix86

Summary: Seahub is the web frontend for Seafile

Group: Networking/File transfer
License: Apache-2.0 AND BSD-3-Clause
Url: https://github.com/haiwen/seahub

Source2: seahub.service
Source3: seahub_settings.py
Source4: seafile-manage
Source5: nginx-seafile.conf.example
Source6: README.ALT.md
Source7: build-static-assets.py
Source8: seafile-upgrade
Source9: seafile-upgrade.py
Source10: seafile-upgrade-migrate.py
Source11: upgrade-gate
Source12: 50-upgrade-gate.conf
Source13: build-frontend-wasm.sh
Source14: README.ALT.ru.md

BuildArch: noarch
BuildRequires(pre): rpm-macros-systemd
Requires: seafile-server /usr/bin/gunicorn python3-module-redis-py redis
# The backend is selected by the Django ENGINE setting, not by an import.
Requires: python3-module-django-dbbackend-mysql
# CairoSVG and dnspython are loaded lazily by runtime thumbnail/DNS paths.
Requires: python3-module-cairosvg >= 2.9.1 python3(dns)
# Markdown is imported directly; automatic Requires did not detect it.
Requires: python3(markdown)
# The service test confirms automatic Requires misses these imports.
Requires: python3(Crypto) python3(requests_oauthlib)
# HEIF thumbnails are optional; pillow-heif is loaded only for HEIF files.
# These Django apps are named as strings in INSTALLED_APPS; RPM does not detect
# statici18n from that setting.
Requires: python3(statici18n) python3(webpack_loader) python3(formtools)
Requires: python3(captcha.image) python3(captcha.fields) python3(django_redis)
Requires: python3-module-jwt >= 2.15.1
Requires: python3-module-pillow >= 13

Packager: Vitaly Lipatov <lav@altlinux.ru>


# Source-url: https://github.com/haiwen/seahub/archive/v%version-server.tar.gz
Source: %name-%version.tar
Source1: %name-development-%version.tar
# https://github.com/haiwen/seahub: distutils is gone in Python 3.12
Patch0: seahub-shibboleth-drop-distutils.patch
Patch1: seahub-build-workers.patch
Patch2: seahub-production-assets.patch
Patch3: seahub-public-branding-permissions.patch
Patch4: seahub-excalidraw-full-fonts.patch
Patch5: seahub-jest-jsdom.patch
Patch6: seahub-excalidraw-preserve-regex.patch

BuildRequires: rpm-build-intro rpm-build-python3 gettext-tools npm clang lld /proc /usr/bin/rollup
BuildRequires: python3(django) python3(statici18n)

AutoProv:yes,nopython
# Installed JavaScript runs in browsers; Node modules are build dependencies.
AutoReq:yes,nonodejs,nonodejs_native

%add_python3_path %_datadir/%name
%allow_python3_import_path %_datadir/%name
# Imports from optional Pro-only tools and external user configuration.
%add_python3_req_skip seahub_settings seafes.config seafes.repo_data seafes.mq seafes.indexes.repo_file.index_local seafes.indexes.wiki.index_wiki_local
# Legacy modules and developer/test-only imports are not runtime requirements.
%add_python3_req_skip fabric.api fabric.colors mod_python django.conf.urls.defaults fpformat django_liveserver.testcases

%description
Seahub is the web frontend for Seafile.

# Fork of the PyPI module: retains the Seahub SQL schema and removes its tests.
%package -n python3-module-seafile-constance
Summary: Dynamic Django configuration with a database backend
Group: Development/Python3
Conflicts: python3-module-django-constance

%description -n python3-module-seafile-constance
Dynamic configuration settings stored in a database and exposed through Django.

# Fork of django-registration: adapted to Seahub's account and activation flow.
%package -n python3-module-seafile-registration
Summary: Django account registration and activation
Group: Development/Python3
Conflicts: python3-module-django-registration

%description -n python3-module-seafile-registration
Django account registration, activation, forms and administration.

# Fork of the PyPI module: integrates versioned acceptance with Seahub accounts.
%package -n python3-module-seafile-termsandconditions
Summary: Django terms and conditions management
Group: Development/Python3
Conflicts: python3-module-django-termsandconditions

%description -n python3-module-seafile-termsandconditions
Versioned terms and conditions with per-user acceptance records for Django.

# Fork of the PyPI module: drops distutils and supports current Seahub/Django.
%package -n python3-module-seafile-shibboleth
Summary: Django Shibboleth authentication integration
Group: Development/Python3
Conflicts: python3-module-django-shibboleth

%description -n python3-module-seafile-shibboleth
Shibboleth authentication integration for Django applications.

# Fork of the PyPI module: ships the API client version integrated by Seahub.
%package -n python3-module-seafile-weworkapi
Summary: Python interface to the WeCom API
Group: Development/Python3
Conflicts: python3-module-weworkapi

%description -n python3-module-seafile-weworkapi
Python client classes for the WeCom corporate messaging API.

%prep
%setup -a1
rm -rf frontend/node_modules/rollup
ln -s %_libexecdir/node_modules/rollup frontend/node_modules/rollup
%autopatch -p1
find -type f -name "*.py" | xargs subst "s|#!/usr/bin/env python$|#!%__python3|"
%__subst "s|python$|python3|" tools/*
%__subst "s|^\([[:space:]]*\)python |\1python3 |" tools/sqlite-to-mysql.sh Makefile *.template
%__subst "s|[[:space:]]python | python3 |g" scripts/*.sh scripts/upgrade/*.sh send_user_notifications.sh.template
%__subst "s|python sqlite2mysql.py|python3 sqlite2mysql.py|g" scripts/sqlite2mysql.sh
%__subst "s|python --version|python3 --version|g" scripts/*.sh scripts/upgrade/*.sh

%build
find locale seahub -name "*.po" -print0 | while IFS= read -r -d "" po; do msgfmt "$po" -o "${po%.po}.mo"; done
cd frontend
sh %SOURCE13 .
BUILD_PATH=build PUBLIC_URL=/media/assets/bundles/ SEAHUB_BUILD_WORKERS=1 GENERATE_SOURCEMAP=false NODE_OPTIONS=--max-old-space-size=4096 npm run build
cd ..
%__python3 %SOURCE7

%check
cd frontend
CI=true npm test -- --runInBand --watchAll=false

%install
mkdir -p %buildroot%_datadir/%name/
cp -a * %buildroot%_datadir/%name/
rm -rf %buildroot%_datadir/%name/tests/
rm -rf %buildroot%_datadir/%name/fabfile/
rm -rf %buildroot%_datadir/%name/seahub/auth/handlers/modpython.py
# South migrations of the bundled django-constance: South is long gone from Django
find %buildroot%_datadir/%name -type d -name tests -prune -exec rm -rf {} +

# Install the modified modules as separate system Python packages. Registration
# and terms refer to Seahub accounts; constance preserves its SQL schema.
mkdir -p %buildroot%python3_sitelibdir
cp -a thirdpart/constance %buildroot%python3_sitelibdir/
cp -a thirdpart/registration %buildroot%python3_sitelibdir/
cp -a thirdpart/termsandconditions %buildroot%python3_sitelibdir/
cp -a thirdpart/shibboleth %buildroot%python3_sitelibdir/
cp -a thirdpart/weworkapi %buildroot%python3_sitelibdir/
rm -rf %buildroot%python3_sitelibdir/constance/backends/database/south_migrations
rm -rf %buildroot%python3_sitelibdir/constance/test
find %buildroot%python3_sitelibdir -type d -name tests -prune -exec rm -rf {} +
rm -rf %buildroot%_datadir/%name/thirdpart
find %buildroot%_datadir/%name/frontend -mindepth 1 -maxdepth 1 ! -name "webpack-stats.pro.json" -exec rm -rf {} +

install -D -m 0644 %SOURCE2 %buildroot%_unitdir/seahub.service
install -D -m 0755 %SOURCE8 %buildroot%_sbindir/seafile-upgrade
install -D -m 0755 %SOURCE9 %buildroot%_datadir/%name/seafile-upgrade.py
install -D -m 0644 %SOURCE10 %buildroot%_datadir/%name/seafile-upgrade-migrate.py
install -D -m 0755 %SOURCE11 %buildroot%_prefix/lib/seafile/upgrade-gate
for unit in seafile seafile-fileserver seahub seafevents seafdav seafile-notification-server; do
    install -D -m 0644 %SOURCE12 \
        "%buildroot%_unitdir/${unit}.service.d/50-upgrade-gate.conf"
done
install -D -m 0640 %SOURCE3 %buildroot%_sysconfdir/seafile/seahub_settings.py
# Development tools and tests are not installed service code.
find %buildroot%_datadir/%name %buildroot%python3_sitelibdir -type f -name tests.py -delete
rm -f %buildroot%_datadir/%name/sdoc-helper.sh %buildroot%_datadir/%name/Makefile
rm -f %buildroot%_datadir/%name/scripts/seafobj_migrate.py %buildroot%_datadir/%name/seahub/test_utils.py
# Keep only upstream upgrade references and their SQL/helper files.
rm -rf %buildroot%_datadir/%name/tools
find %buildroot%_datadir/%name/scripts -mindepth 1 -maxdepth 1 ! -name upgrade -exec rm -rf {} +
rm -f %buildroot%_datadir/%name/bin/*.template
find %buildroot%_datadir/%name -type f -name '*.po' -delete
rm -f %buildroot%_datadir/%name/dev-requirements.txt \
    %buildroot%_datadir/%name/code-check.sh \
    %buildroot%_datadir/%name/README %buildroot%_datadir/%name/README.*
find %buildroot%_datadir/%name -type f -iname 'README*' -delete
mkdir -p %buildroot%_var/lib/seafile/seahub-data/{avatars,custom/templates,thumbnail,cache}
install -D -m 0755 %SOURCE4 %buildroot%_bindir/seafile-manage
install -D -m 0644 %SOURCE5 %buildroot%_docdir/%name-%version/nginx-seafile.conf.example
install -m 0644 %SOURCE6 %buildroot%_docdir/%name-%version/README.ALT.md
install -m 0644 %SOURCE14 %buildroot%_docdir/%name-%version/README.ALT.ru.md

%files
%_unitdir/seahub.service
%_unitdir/seafile.service.d/50-upgrade-gate.conf
%_unitdir/seafile-fileserver.service.d/50-upgrade-gate.conf
%_unitdir/seahub.service.d/50-upgrade-gate.conf
%_unitdir/seafevents.service.d/50-upgrade-gate.conf
%_unitdir/seafdav.service.d/50-upgrade-gate.conf
%_unitdir/seafile-notification-server.service.d/50-upgrade-gate.conf
%_sbindir/seafile-upgrade
%_prefix/lib/seafile/upgrade-gate
%config(noreplace) %attr(0640,root,seafile) %_sysconfdir/seafile/seahub_settings.py
%_datadir/%name/
%dir %attr(0755,seafile,seafile) %_var/lib/seafile/seahub-data
%dir %attr(0755,seafile,seafile) %_var/lib/seafile/seahub-data/avatars
%dir %attr(0755,seafile,seafile) %_var/lib/seafile/seahub-data/custom
%dir %attr(0750,seafile,seafile) %_var/lib/seafile/seahub-data/custom/templates
%dir %attr(0750,seafile,seafile) %_var/lib/seafile/seahub-data/thumbnail
%dir %attr(0750,seafile,seafile) %_var/lib/seafile/seahub-data/cache
%_bindir/seafile-manage
%_docdir/%name-%version/

%post
if [ "$1" -ge 2 ]; then
    echo "Seafile database upgrade may be required; review seafile-upgrade status and run."
else
    echo "Initialize new databases with seafile-upgrade init; see README.ALT."
fi

%post_systemd_postponed seahub.service
%preun_systemd seahub.service

%files -n python3-module-seafile-constance
%doc LICENSE.txt LICENSE-thirdparty.txt
%python3_sitelibdir/constance/

%files -n python3-module-seafile-registration
%doc LICENSE.txt LICENSE-thirdparty.txt
%python3_sitelibdir/registration/

%files -n python3-module-seafile-termsandconditions
%doc LICENSE.txt LICENSE-thirdparty.txt
%python3_sitelibdir/termsandconditions/

%files -n python3-module-seafile-shibboleth
%doc LICENSE.txt LICENSE-thirdparty.txt
%python3_sitelibdir/shibboleth/

%files -n python3-module-seafile-weworkapi
%doc LICENSE.txt LICENSE-thirdparty.txt
%python3_sitelibdir/weworkapi/

%changelog
* Wed Dec 02 2026 Vitaly Lipatov <lav@altlinux.ru> 13.0.30-alt3
- make HEIF thumbnail support optional on architectures without pillow-heif.

* Tue Dec 01 2026 Vitaly Lipatov <lav@altlinux.ru> 13.0.30-alt2
- exclude i586 because node-rollup is unavailable there.

* Mon Nov 30 2026 Vitaly Lipatov <lav@altlinux.ru> 13.0.30-alt1
- new version (13.0.30) via gear-uupdate
- require Redis for the session cache backend.
- initialize Seahub environment paths during database setup.
- run schema validation after the full major upgrade chain.
- prepare missing legacy columns before the 10-to-11 SQL upgrade.
- rebuild WebAssembly modules from C sources.
- drop duplicate sources and prebuilt WebAssembly from the vendor.
- update frontend dependencies; record remaining audit risks.
- add controlled database upgrades with upstream SQL and service start gates
- build the frontend from source
- add a service unit, management helper and nginx example
- document package configuration and upgrade status
- split modified Django modules into separate Python packages
  + constance, registration, termsandconditions, shibboleth and weworkapi
- require system CairoSVG 2.9.1 and dnspython for lazy runtime imports
- require Markdown for rendering formatted content
- require crypto, OAuth and HEIF modules for optional runtime paths
- store service state and private caches below /var/lib/seafile
- serve public branding and avatars with explicit upload permissions
- make Shibboleth compatible with Python 3.12 without distutils

* Mon Feb 03 2020 Vitaly Lipatov <lav@altlinux.ru> 7.1.1-alt1
- new version 7.1.1 (with rpmrb script)
- build from a tarball
- switch to python3

* Tue Aug 30 2016 Vitaly Lipatov <lav@altlinux.ru> 5.1.4-alt1
- initial build for ALT Linux Sisyphus
