%define assembly public/selfhosted/assemblies/nexus-repository-core/target/assembly

Name:    nexus
Version: 3.98.1
Release: alt1

Summary: Cloud-Native Binary Artifact Management
License: EPL-1.0
Group:   System/Configuration/Packaging
URL:	 https://www.sonatype.com/products/sonatype-nexus-repository
VCS:     https://github.com/sonatype/nexus-public

Source0: %name-%version.tar
Source1: m2.tar
Source2: node.tar
Source3: nexus.service
Source4: nexus.sysconfig

Patch0: nexus-yarn1.patch
Patch1: nexus-ldap.patch

ExclusiveArch: x86_64 aarch64

BuildRequires(pre): rpm-build-java
BuildRequires: java-21-openjdk-devel
BuildRequires: maven-local

BuildRequires: git-core
BuildRequires: node-devel
BuildRequires: node-gyp
BuildRequires: yarn

AutoReqProv: yes, noosgi-fc
Requires: java-21-openjdk-headless

%description
Manage, store, and distribute software applications, AI/ML models, and
components with speed, reliability, and control at scale. Our industry-leading
binary artifact repository tool is trusted by millions - including 70 percent
of the Fortune 100.

%prep
%setup -a1 -a2
%autopatch -p1

cp node/yarn.lock yarn.lock
printf '%s\n' 'yarn-offline-mirror "./node/cache"' > .yarnrc

%pom_remove_plugin -r :maven-enforcer-plugin
%pom_remove_plugin -r :git-build-hook-maven-plugin
%pom_remove_plugin -r :frontend-maven-plugin

%build
export CI=true
export YARN_CACHE_FOLDER="$PWD/.yarn-cache"

npm_config_nodedir=%_prefix npm_config_node_gyp=%_bindir/node-gyp \
    yarn install --offline --frozen-lockfile --ignore-engines --non-interactive

yarn workspace @sonatype/nexus-ui-plugin run compile-js
(
    cd public/common/components/nexus-ui-plugin
    dist="$PWD/target/dist"
    cp package.json "$dist/"
    cd src/frontend/src
    find . -type f \( -name '*.scss' -o -name '*.png' -o -name '*.svg' \) \
        -exec cp --parents -t "$dist" -- {} +
)
yarn workspace @sonatype/nexus-coreui-plugin run build-no-lint
yarn workspace @sonatype/nexus-rapture run build-no-lint

export JAVA_HOME=%_prefix/lib/jvm/java-21-openjdk
mvn -o install -DskipTests '-Dmaven.version.range=[3.8.8,)' -Dmaven.repo.local="$PWD/m2"

%install
mkdir -p %buildroot%_libexecdir/%name
cp -a %assembly/. %buildroot%_libexecdir/%name/
chmod 0755 %buildroot%_libexecdir/%name/bin/nexus

install -Dpm 0644 %SOURCE3 %buildroot%_unitdir/%name.service
install -Dpm 0644 %SOURCE4 %buildroot%_sysconfdir/sysconfig/%name

mkdir -p %buildroot%_sharedstatedir/%name %buildroot%_logdir/%name

%post
%systemd_post %name.service

%preun
%systemd_preun %name.service

%files
%doc *.md LICENSE.txt
%_libexecdir/%name
%config(noreplace) %_unitdir/%name.service
%config(noreplace) %_sysconfdir/sysconfig/%name
%dir %_sharedstatedir/%name
%dir %_logdir/%name

%changelog
* Sat Dec 19 2026 Evgeniy Serov <scala@altlinux.org> 3.98.1-alt1
- Updated to 3.98.1.
- Hide LDAP settings when the LDAP plugin is unavailable (closes: #61923).
- Security fixes (fixes: CVE-2026-97666, CVE-2026-97712,
  CVE-2026-113367, CVE-2026-113368, CVE-2026-113370,
  CVE-2026-113371, CVE-2026-136955).

* Thu Oct 01 2026 Evgeniy Serov <scala@altlinux.org> 3.96.4-alt1
- Updated to 3.96.4 (closes: #57393).
- Enabled aarch64 build.
- Security fixes (fixes: CVE-2022-1471, CVE-2022-40664, CVE-2023-34478,
  CVE-2023-4218, CVE-2023-6378, CVE-2024-47554, CVE-2024-4956,
  CVE-2024-5764, CVE-2026-3048, CVE-2026-3199, CVE-2026-3329,
  CVE-2026-3438, CVE-2026-5189, CVE-2026-7308, CVE-2026-7494,
  CVE-2026-10741, CVE-2026-10748, CVE-2026-11403, CVE-2026-14644,
  CVE-2026-14645, CVE-2026-14646, CVE-2026-17593, CVE-2026-17594,
  CVE-2026-17595, CVE-2026-17596, CVE-2026-17597, CVE-2026-17599,
  CVE-2026-17600, CVE-2026-17601, CVE-2026-17603, CVE-2026-77121,
  CVE-2026-77122, CVE-2026-77123, CVE-2026-77124, CVE-2026-77125).

* Mon Dec 29 2025 Evgeniy Serov <scala@altlinux.org> 3.42.0-alt2
- Fix JAVA_HOME in nexus.service.

* Sat Dec 27 2025 Evgeniy Serov <scala@altlinux.org> 3.42.0-alt1
- Initial build for Sisyphus.
