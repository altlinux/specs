
Name: intellij-plugin-structure
Version: 3.335
Release: alt1

Summary: Libraries for inspecting JetBrains IDE plugins
License: Apache-2.0
Group: Development/Java
URL: https://github.com/JetBrains/intellij-plugin-verifier/tree/master/intellij-plugin-structure
VCS: https://github.com/JetBrains/intellij-plugin-verifier.git

Source0: %name-%version.tar
Patch0: %name-system.patch

BuildArch: noarch

BuildRequires(pre): rpm-macros-gradle
BuildRequires: xgradle
BuildRequires: java-21-openjdk-devel
BuildRequires: java-17-openjdk-devel
BuildRequires: mvn(org.jetbrains.kotlin:kotlin-gradle-plugin)
BuildRequires: mvn(org.jetbrains.kotlin:kotlin-reflect)
BuildRequires: mvn(org.jetbrains.kotlin:kotlin-test)
BuildRequires: mvn(org.jetbrains:annotations)
BuildRequires: mvn(org.slf4j:slf4j-api:2)
BuildRequires: mvn(commons-io:commons-io)
BuildRequires: mvn(com.github.ben-manes.caffeine:caffeine)
BuildRequires: mvn(org.apache.commons:commons-compress)
BuildRequires: mvn(org.tukaani:xz)
BuildRequires: mvn(org.jetbrains.intellij.deps:trove4j)
BuildRequires: mvn(org.jsoup:jsoup)
BuildRequires: mvn(org.atteo:evo-inflector)
BuildRequires: mvn(com.fasterxml.jackson.module:jackson-module-kotlin)
BuildRequires: mvn(org.jdom:jdom2)
BuildRequires: mvn(jakarta.xml.bind:jakarta.xml.bind-api)
BuildRequires: mvn(org.glassfish.jaxb:jaxb-runtime)
BuildRequires: mvn(com.squareup.okhttp3:okhttp)
BuildRequires: mvn(junit:junit)
BuildRequires: mvn(org.assertj:assertj-core)
BuildRequires: mvn(com.google.jimfs:jimfs)
BuildRequires: mvn(net.bytebuddy:byte-buddy)
BuildRequires: mvn(org.ow2.asm:asm)

%description
Base library used to inspect and parse plugins for JetBrains IDEs.

%package intellij
Summary:        JetBrains IDE plugin structure library
Group:          Development/Java

%description intellij
Library for parsing JetBrains IDE plugins and checking Marketplace requirements.

%prep
%setup -q
%autopatch -p1

%build
cd intellij-plugin-structure
%gradle_publish -PstructureVersion=%version

%install
cd intellij-plugin-structure
%mvn_package :structure-base
%mvn_package :structure-intellij intellij
%gradle_register --artifacts=structure-base,structure-intellij
%gradle_install

%check
cd intellij-plugin-structure
%gradle_check -PstructureVersion=%version

%files -f intellij-plugin-structure/.mfiles
%doc LICENSE

%files intellij -f intellij-plugin-structure/.mfiles-intellij

%changelog
* Sun Nov 29 2026 Ivan Khanas <xeno@altlinux.org> 3.335-alt1
- Initial build for ALT Linux.
