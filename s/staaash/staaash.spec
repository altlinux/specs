%global _unpackaged_files_terminate_build 1
%def_with check

Name: staaash
Version: 2.3.0
Release: alt1
Summary: Self-hosted file storage and sharing server
License: AGPL-3.0-only
Group: System/Servers
URL: https://staaash.org
VCS: https://github.com/itsmeares/staaash

Source: %name-%version.tar
Source1: vendor.tar
Source2: %name.service
Source3: %name-worker.service
Source4: %name.sysusers
Source5: %name.sysconfig
Source6: install-runtime.mjs

ExclusiveArch: x86_64
BuildArch: noarch

BuildRequires: node
BuildRequires: /proc

Requires: ffmpeg
Requires: ffprobe
Requires: libraw-samples
Requires: node
Requires: tesseract
Requires: tesseract-langpack-en
Requires: poppler

%description
A free, open-source file drive you run on your own server.
Open your files in the browser, share them with a link,
and sync folders with your computer.

%prep
%setup -a1
cp -a vendor/node_modules .
for dir in apps/web apps/worker packages/config packages/db packages/ui; do
    cp -a vendor/$dir/node_modules $dir/
done
rm -rf vendor

%build
export PATH="$PWD/node_modules/.bin:$PATH"
export VP_GIT_HOOKS=0
(cd packages/config && tsc -p tsconfig.json)
(cd packages/db && vp pack)
(cd apps/worker && tsc -p tsconfig.json)
(cd apps/web && vp build && node scripts/compress-assets.mjs && vp pack)

%install
node %SOURCE6 %buildroot%_datadir/%name
find %buildroot%_datadir/%name/worker/dist -name '*.test.js' -delete
install -Dm0644 %SOURCE2 %buildroot%_unitdir/%name.service
install -Dm0644 %SOURCE3 %buildroot%_unitdir/%name-worker.service
install -Dm0644 %SOURCE4 %buildroot%_sysusersdir/%name.conf
install -Dm0600 %SOURCE5 %buildroot%_sysconfdir/sysconfig/%name
install -d %buildroot%_sharedstatedir/%name

%check
node apps/worker/scripts/check-built-runtime.mjs
cd %buildroot%_datadir/%name
test -s web/dist/client/index.html
node --check web/dist/server/main.mjs
node --check web/dist/server/prepare-database.mjs
node --check worker/dist/index.js
node --input-type=module -e 'import "pg"; import "@staaash/db/jobs"; import "./worker/dist/runtime-version.js";'

%pre
%sysusers_create_package %name %SOURCE4

%post
%post_service %name
%post_service %name-worker

%preun
%preun_service %name-worker
%preun_service %name

%files
%_datadir/%name
%_unitdir/%name.service
%_unitdir/%name-worker.service
%_sysusersdir/%name.conf
%config(noreplace) %_sysconfdir/sysconfig/%name
%dir %attr(0750, _%name, _%name) %_sharedstatedir/%name

%changelog
* Mon Dec 28 2026 Alexander Makeenkov <amakeenk@altlinux.org> 2.3.0-alt1
- Initial build for ALT.
