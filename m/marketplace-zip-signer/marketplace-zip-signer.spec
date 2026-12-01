Name: marketplace-zip-signer
Version: 0.1.45
Release: alt1

Summary: JetBrains Marketplace ZIP signature library
License: Apache-2.0
Group: Development/Java
URL: https://github.com/JetBrains/marketplace-zip-signer
VCS: https://github.com/JetBrains/marketplace-zip-signer

Source: %name-%version.tar
Patch: %name-alt.patch

BuildArch: noarch

BuildRequires(pre): rpm-macros-gradle
BuildRequires: xgradle
BuildRequires: kotlin-gradle-plugin
BuildRequires: java-21-openjdk-devel
BuildRequires: maven-local
BuildRequires: protobuf-compiler
BuildRequires: mvn(com.google.protobuf:protobuf-java)
BuildRequires: mvn(org.bouncycastle:bcpkix-jdk18on)
BuildRequires: mvn(junit:junit)

%description
Library for signing and verifying ZIP archives used by the JetBrains plugin
installer.

%prep
%setup
%autopatch -p1
%mvn_package :::sources: __noinstall
%mvn_package :::javadoc: __noinstall

%build
%gradle_publish -PprojectVersion=%version

%install
%gradle_register --artifacts=marketplace-zip-signer-
%gradle_install

%check
%gradle_check :lib:check

%files -f .mfiles
%doc README.md CHANGELOG.md LICENSE

%changelog
* Sun Nov 29 2026 Ivan Khanas <xeno@altlinux.org> 0.1.45-alt1
- Initial build for ALT.
