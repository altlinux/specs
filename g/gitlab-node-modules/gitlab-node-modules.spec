%define gitlab_node_dir %_datadir/%name

Name: gitlab-node-modules
Version: 18.0.6
Release: alt1

Summary: Node.js modules to build the GitLab frontend

# Aggregate licenses of the bundled npm packages.
License: 0BSD AND Apache-2.0 AND Apache-2.0 WITH LLVM-exception AND BSD-2-Clause AND BSD-3-Clause AND BlueOak-1.0.0 AND CC-BY-3.0 AND CC-BY-4.0 AND CC0-1.0 AND EPL-2.0 AND ISC AND MIT AND MIT-0 AND MPL-2.0 AND MulanPSL-2.0 AND OFL-1.1 AND Python-2.0 AND Unlicense AND Zlib
Group: Development/Other
Url: https://gitlab.com/gitlab-org/gitlab-foss

# Source-url: https://gitlab.com/gitlab-org/gitlab-foss/-/archive/v%version/gitlab-foss-v%version.tar.gz
Source: %name-%version.tar
Source1: %name-development-%version.tar

# webpack 4 and loader-utils hash md4 with a prebuilt WebAssembly module
Patch1: %name-md4-native-hash.patch

BuildArch: noarch

# The modules are only used by webpack to build gitlab-ce: they provide
# nothing to the system, and the scripts of the modules (shell, python, lua
# and other tools of their authors) are not run.
AutoReqProv: no

BuildRequires: node

%description
Node.js modules (node_modules) of the GitLab frontend, installed with yarn
from package.json and yarn.lock of GitLab FOSS %version with the GitLab
patches applied (as the postinstall script does).

The package is used to build the frontend assets of gitlab-ce with webpack
without network access. Prebuilt binaries and WebAssembly modules (also
embedded into JavaScript) are removed from the modules.

%prep
%setup -a1
%patch1 -p1

%build
# apply the GitLab patches to the modules (postinstall step of GitLab)
node node_modules/patch-package/index.js --error-on-fail --error-on-warn

%install
mkdir -p %buildroot%gitlab_node_dir
cp -a node_modules package.json yarn.lock %buildroot%gitlab_node_dir/

%files
%doc LICENSE
%gitlab_node_dir/

%changelog
* Sun Nov 29 2026 Vitaly Lipatov <lav@altlinux.ru> 18.0.6-alt1
- initial build for ALT Sisyphus
