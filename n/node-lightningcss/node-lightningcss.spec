Name: node-lightningcss
Version: 1.33.0
Release: alt2

Summary: CSS parser, transformer and minifier for Node.js

License: MPL-2.0 AND MIT AND Unicode-3.0
Group: Development/Other
Url: https://github.com/parcel-bundler/lightningcss
# Source-url: %url/archive/refs/tags/v%version.tar.gz
Source: %name-%version.tar
Source1: %name-development-%version.tar
Source2: config.toml
Patch0: lightningcss-local-binding.patch

BuildRequires(pre): rpm-macros-rust rpm-macros-nodejs
BuildRequires: rpm-build-rust rpm-build-nodejs node-devel gcc-c++ /proc

AutoReq: yes,nonodejs,nonodejs_native,noshebang
AutoProv: yes,nonodejs
Requires: /usr/bin/node

# the same module was also packaged as lightningcss
Provides: lightningcss = %EVR
Obsoletes: lightningcss < 1.33.0-alt2

%description
Lightning CSS is a CSS parser, transformer, bundler and minifier with
Node.js bindings compiled from Rust sources.

%prep
%setup -a1
install -Dm644 %SOURCE2 .cargo/config.toml
%patch0 -p1

%build
%rust_build -p lightningcss_node --frozen
mkdir bundled-licenses
find vendor -mindepth 2 -maxdepth 2 -type f \( -iname 'license*' -o -iname 'copying*' \) \
    -exec cp --parents --target-directory=bundled-licenses {} +

%install
module=%buildroot%nodejs_sitelib/lightningcss
mkdir -p "$module/node"
cp -a package.json "$module/"
cp -a node/*.js node/*.mjs node/*.d.ts "$module/node/"
install -m644 target/release/liblightningcss_node.so "$module/lightningcss.node"
node -e 'const fs=require("fs"),f=process.argv[1],p=JSON.parse(fs.readFileSync(f));delete p.dependencies;delete p.optionalDependencies;delete p.devDependencies;delete p.scripts;fs.writeFileSync(f,JSON.stringify(p,null,2)+"\n")' "$module/package.json"

%files
%doc LICENSE README.md bundled-licenses
%nodejs_sitelib/lightningcss/

%changelog
* Wed Dec 30 2026 Vitaly Lipatov <lav@altlinux.ru> 1.33.0-alt2
- replace the duplicate lightningcss package (closes: #62176)

* Wed Nov 11 2026 Vitaly Lipatov <lav@altlinux.ru> 1.33.0-alt1
- initial build for ALT Sisyphus.
