%define _unpackaged_files_terminate_build 1
%def_with check

Name: browsh
Version: 1.8.3
Release: alt1

Summary: Terminal web browser powered by Firefox
License: LGPL-2.1-only
Group: Networking/WWW
Url: https://www.brow.sh/
VCS: https://github.com/browsh-org/browsh.git
# Firefox does not support i586.
ExcludeArch: i586

Source: %name-%version.tar
Source1: vendor.tar
Source2: node_modules.tar
Patch: %name-%version-alt.patch

Requires: firefox
Requires: procps
Requires: which

BuildRequires: esbuild
BuildRequires: golang
BuildRequires: zip

%description
Browsh renders web pages in a text terminal using headless Firefox.
It supports JavaScript, images and video and can also serve rendered
pages over HTTP.

%prep
%setup -a1 -a2
%autopatch -p1
mv vendor interfacer/
mkdir licenses
find interfacer/vendor node_modules -type f \( -iname 'license*' -o -iname 'notice*' \) \
    -exec cp --parents -t licenses {} +

%build
cd webext
NODE_PATH="$PWD/src" esbuild background.js content.js --bundle --outdir=dist \
    --define:DEVELOPMENT=true --define:TEST=false --define:PRODUCTION=false
cp -r assets dist/
sed 's/BROWSH_VERSION/%version/' manifest.json > dist/manifest.json
cd dist
zip -Xqr ../../interfacer/src/browsh/browsh.xpi .
cd ../../interfacer
go build -mod=vendor -trimpath -o browsh ./cmd/browsh

%install
install -Dm755 interfacer/browsh %buildroot%_bindir/browsh

%check
cd interfacer
go test -mod=vendor ./src/...
./browsh --version 2>&1 | grep -Fx %version

%files
%doc LICENSE licenses
%_bindir/browsh

%changelog
* Thu Dec 31 2026 Ajrat Makhmutov <rauty@altlinux.org> 1.8.3-alt1
- Initial build for Sisyphus.
