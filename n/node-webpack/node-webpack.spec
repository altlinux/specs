%define node_module webpack

%filter_from_requires /^nodejs.engine./d
%{?nodejs_find_provides_and_requires}

Name: node-webpack
Version: 5.114.2
Release: alt1

Summary: A bundler for javascript and friends

License: MIT
Group: Development/Other
Url: https://github.com/webpack/webpack

Packager: Vitaly Lipatov <lav@altlinux.ru>

# Source-url: https://github.com/webpack/webpack/archive/v%version.tar.gz
Source: %name-%version.tar

#Source1: %name-preloaded-%version.tar
Source2: %name-production-%version.tar

BuildArch: noarch

BuildRequires(pre): rpm-build-intro >= 1.9.18

BuildRequires: rpm-build-nodejs node
BuildRequires(pre): rpm-macros-nodejs

Requires: node >= 10.13.0
# rpm-build-nodejs

Provides: nodejs-%node_module = %version-%release
Obsoletes: nodejs-%node_module < %version
Provides: %node_module = %version-%release
Obsoletes: %node_module < %version

AutoReq: no
AutoProv: no
Requires: node

%description
A bundler for javascript and friends. Packs many modules into a few bundled assets.
Code Splitting allows for loading parts of the application on demand.
Through "loaders", modules can be CommonJs, AMD, ES6 modules, CSS, Images,
JSON, Coffeescript, LESS, ... and your custom stuff.

%prep
%setup -a 2

%build

# do not work without development requires
# and needs xvfb-maybe
#%check
#npm test

%install
# replace node_modules with got after npm install --production
#rm -rf node_modules
#tar xf %SOURCE2

mkdir -p %buildroot%nodejs_sitelib/%node_module/
cp -a * %buildroot/%nodejs_sitelib/%node_module/
rm -rf %buildroot/%nodejs_sitelib/%node_module/test/
rm -rf %buildroot/%nodejs_sitelib/%node_module/examples/

%files
%doc LICENSE README.md
%nodejs_sitelib/%node_module/

%changelog
* Thu Dec 24 2026 Vitaly Lipatov <lav@altlinux.ru> 5.114.2-alt1
- new version 5.114.2

* Tue Dec 22 2026 Vitaly Lipatov <lav@altlinux.ru> 5.114.1-alt1
- new version 5.114.1

* Sat Dec 19 2026 Vitaly Lipatov <lav@altlinux.ru> 5.114.0-alt1
- new version 5.114.0

* Tue Dec 15 2026 Vitaly Lipatov <lav@altlinux.ru> 5.113.0-alt1
- new version 5.113.0

* Wed Oct 28 2026 Vitaly Lipatov <lav@altlinux.ru> 5.112.2-alt1
- new version 5.112.2

* Fri Oct 16 2026 Vitaly Lipatov <lav@altlinux.ru> 5.112.0-alt1
- new version 5.112.0
- fixed License tag to SPDX MIT

* Tue Oct 06 2026 Vitaly Lipatov <lav@altlinux.ru> 5.111.1-alt1
- new version 5.111.1

* Fri Jul 17 2026 Vitaly Lipatov <lav@altlinux.ru> 5.108.4-alt1
- new version 5.108.4

* Thu Mar 12 2026 Vitaly Lipatov <lav@altlinux.ru> 5.105.4-alt1
- new version 5.105.4
- remove examples dir (contains ELF binary, breaks noarch)

* Sun Dec 19 2021 Vitaly Lipatov <lav@altlinux.ru> 5.65.0-alt1
- new version 5.65.0 (with rpmrb script)

* Tue Feb 23 2021 Vitaly Lipatov <lav@altlinux.ru> 5.24.0-alt1
- new version 5.24.0 (with rpmrb script)

* Tue Oct 13 2020 Vitaly Lipatov <lav@altlinux.ru> 5.0.0-alt1
- new version 5.0.0 (with rpmrb script)

* Tue Oct 29 2019 Vitaly Lipatov <lav@altlinux.ru> 4.41.2-alt1
- initial build for ALT Sisyphus
