Name: node-tailwindcss-oxide
Version: 4.3.5
Release: alt2

Summary: Native Node.js module for Tailwind CSS

License: MIT AND (MIT OR Apache-2.0) AND Unicode-DFS-2016 AND (Apache-2.0 OR MIT) AND (CC0-1.0 OR MIT-0 OR Apache-2.0) AND ISC AND (MIT OR Apache-2.0) AND MPL-2.0 AND (Unlicense OR MIT) AND (Apache-2.0 WITH LLVM-exception OR Apache-2.0 OR MIT)
Group: Development/Other
URL: https://github.com/tailwindlabs/tailwindcss
# Source-url: https://github.com/tailwindlabs/tailwindcss/archive/refs/tags/v%version.tar.gz
Source: %name-%version.tar
Source1: %name-development-%version.tar
Source2: config.toml
Source3: index.js
Source4: smoke-test.js

BuildRequires(pre): rpm-macros-rust rpm-macros-nodejs
BuildRequires: rpm-build-rust rpm-build-nodejs node /proc

AutoReq: yes,nonodejs,nonodejs_native,noshebang
AutoProv: yes,nonodejs
Requires: /usr/bin/node

%description
Native Node.js module @tailwindcss/oxide used by Tailwind CSS.

%prep
%setup -a1
install -vD %SOURCE2 .cargo/config.toml

%build
%rust_build -p tailwind-oxide --frozen

%install
module=%buildroot%nodejs_sitelib/@tailwindcss/oxide
install -d "$module"
install -m644 %SOURCE3 %SOURCE4 "$module/"
platform="linux-$(node -p 'process.arch')-gnu"
install -m755 target/release/libtailwind_oxide.so "$module/tailwindcss-oxide.$platform.node"
mkdir bundled-licenses
find vendor -mindepth 2 -maxdepth 2 -type f \( -iname 'license*' -o -iname 'copying*' \) \
    -exec cp --parents --target-directory=bundled-licenses {} +

%check
node %buildroot%nodejs_sitelib/@tailwindcss/oxide/smoke-test.js

%files
%doc README.md LICENSE bundled-licenses
%dir %nodejs_sitelib/@tailwindcss
%nodejs_sitelib/@tailwindcss/oxide/

%changelog
* Sat Dec 26 2026 Vitaly Lipatov <lav@altlinux.ru> 4.3.5-alt2
- expose the Scanner named export to ES modules.
- own the @tailwindcss scope directory.

* Thu Dec 03 2026 Vitaly Lipatov <lav@altlinux.ru> 4.3.5-alt1
- new version 4.3.5

* Sun Nov 29 2026 Vitaly Lipatov <lav@altlinux.ru> 4.3.3-alt1
- initial build for Sisyphus
