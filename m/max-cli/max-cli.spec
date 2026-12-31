%define _unpackaged_files_terminate_build 1
%def_with check
%define pname @wirecat/max-cli

Name: max-cli
Version: 0.135.5
Release: alt1

Summary: Command-line client for MAX Messenger and its Bot API
License: Apache-2.0
Group: Networking/Instant messaging
Url: https://github.com/WireCatLabs/max-cli
VCS: https://github.com/WireCatLabs/max-cli.git

Source: %name-%version.tar
Source1: vendor.tar
Patch1: cli-base-rpm-installer.patch
Patch2: cli-core-sqlite-system-vec.patch
Patch3: esbuild-system-binary.patch
Patch4: esbuild-service-version.patch
Patch5: esbuild-text-metafile.patch

Requires: node
Requires: python3-module-sqlite-vec

BuildRequires(pre): rpm-macros-nodejs
BuildRequires(pre): rpm-macros-python3
BuildRequires: esbuild
BuildRequires: node
BuildRequires: node-typescript

%if_with check
BuildRequires: python3-module-sqlite-vec
%endif

%description
Manage a personal MAX account or a bot from the command line.
The client supports scripts with structured output and a local
SQLite message archive.

%prep
%setup -a1
%autopatch -p1
sed -i 's|@SQLITE_VEC_PATH@|%python3_sitelibdir/sqlite_vec/vec0.so|' \
    node_modules/@wirecat/cli-core-sqlite/index.js

%build
mkdir -p node_modules/.bin
ln -s ../@wirecat/cli-base/dist/bundle/cli-dev.js node_modules/.bin/cli-dev
export PATH="$PWD/node_modules/.bin:$PATH"
export ESBUILD_BINARY_PATH=%_bindir/esbuild
tsc --build --force && cli-dev bundle --bin dist/bin/max.js --external ws

%install
mkdir -p package/contracts %buildroot%_bindir
mv dist package.json skills scenarios package/
cp contracts/wirecat.json package/contracts/
pushd package
touch .npmignore .gitignore
%npm_install
popd

app=%buildroot%nodejs_sitelib/%pname
rm -rf node_modules/{.bin,@types,undici-types,esbuild}
find node_modules -name '*.d.ts' -delete
mv node_modules/@wirecat/cli-core/{dist/charts/fonts/OFL.txt,THIRD_PARTY_NOTICES} .
mv node_modules "$app/"
chmod 755 "$app/dist/bin/max.js"
ln -sr "$app/dist/bin/max.js" %buildroot%_bindir/max
ln -s max %buildroot%_bindir/wcat-max

%check
cd %buildroot%nodejs_sitelib/%pname
test ! -e node_modules/@wirecat/cli-core-sqlite/vec0.so
test ! -L node_modules/@wirecat/cli-core-sqlite/vec0.so
test "$(%buildroot%_bindir/max --version)" = "%version"
%buildroot%_bindir/wcat-max --help
test ! -e %buildroot%_bindir/wcat
%buildroot%_bindir/wcat-max --wcat-describe > /dev/null
%__nodejs --input-type=module -e '
import { strictEqual } from "node:assert";
import { installerOf } from "@wirecat/cli-base/update";
import { extensionFor } from "@wirecat/cli-core-sqlite";
import { DatabaseSync } from "node:sqlite";
strictEqual(installerOf(process.cwd() + "/dist/bin/max.js"), "unknown");
strictEqual(extensionFor(), "%python3_sitelibdir/sqlite_vec/vec0.so");
const db = new DatabaseSync(":memory:", { allowExtension: true });
db.loadExtension(extensionFor());
const distance = db.prepare("select vec_distance_L2(?, ?) as d");
strictEqual(distance.get("[0,0]", "[3,4]").d, 5);
db.close();
'

%files
%doc LICENSE OFL.txt THIRD_PARTY_NOTICES
%_bindir/max
%_bindir/wcat-max
%dir %nodejs_sitelib/@wirecat
%nodejs_sitelib/%pname

%changelog
* Thu Dec 31 2026 Ajrat Makhmutov <rauty@altlinux.org> 0.135.5-alt1
- updated from 0.135.3 to 0.135.5

* Mon Dec 21 2026 Ajrat Makhmutov <rauty@altlinux.org> 0.135.3-alt1
- Initial build for Sisyphus.
