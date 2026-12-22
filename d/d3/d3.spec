%define _unpackaged_files_terminate_build 1
%define jsdir %_datadir/javascript/%name

Name: d3
Version: 7.9.2
Release: alt1

Summary: Data visualization library for JavaScript
License: ISC AND BSD-3-Clause AND MIT AND Unlicense
Group: Development/Other
URL: https://d3js.org/
VCS: https://github.com/d3/d3.git

Source0: %name-%version.tar
Source1: %name-%version-npm-sources.tar
Source2: d3-prepare.mjs
Source3: d3-check.mjs
Source4: d3-umd-banner.js
Source5: d3-umd-footer.js

BuildArch: noarch
BuildRequires: esbuild
BuildRequires: node

%description
D3 provides tools for manipulating documents using data. It includes scales,
axes, geographic projections, shapes, layouts, transitions and interactions.
The browser and ECMAScript bundles are built from the modules in the upstream
release lockfile.

%prep
%setup -q -a 1
mv %name-%version-npm-sources node_modules
node --input-type=module < %SOURCE2

%build
banner=$(cat %SOURCE4)
footer=$(cat %SOURCE5)
esbuild bundle.js --bundle --format=iife --global-name=result \
    --banner:js="$banner" --footer:js="$footer" --outfile=dist/d3.js
esbuild bundle.js --bundle --format=iife --global-name=result --minify \
    --banner:js="$banner" --footer:js="$footer" --outfile=dist/d3.min.js
esbuild bundle.js --bundle --format=esm --outfile=dist/d3.mjs
esbuild bundle.js --bundle --format=esm --minify --outfile=dist/d3.min.mjs

%install
install -Dm0644 -t %buildroot%jsdir dist/d3.js dist/d3.min.js \
    dist/d3.mjs dist/d3.min.mjs
mkdir -p module-licenses
for source in node_modules/*/; do
    module=$(basename "$source")
    for license in "$source"LICENSE* "$source"LICENSE.* "$source"license* \
        "$source"COPYING*; do
        [ -f "$license" ] || continue
        install -Dm0644 "$license" "module-licenses/$module/${license##*/}"
    done
    test -d "module-licenses/$module"
done

%check
node --input-type=module < %SOURCE3

%files
%doc LICENSE module-licenses
%doc API.md CHANGES.md
%jsdir

%changelog
* Thu Dec 10 2026 Ivan Khanas <xeno@altlinux.org> 7.9.2-alt1
- Initial build for ALT.
