%define _unpackaged_files_terminate_build 1

Name: picocontainer
Version: 2.16
Release: alt1

Summary: Lightweight dependency injection container for Java
License: BSD-3-Clause
Group: Development/Java
Url: https://github.com/picocontainer/PicoContainer2
Vcs: https://github.com/picocontainer/PicoContainer2.git
Packager: Ivan Khanas <xeno@altlinux.org>

Source: %name-%version.tar
Patch0: %name-system.patch

BuildArch: noarch

BuildRequires(pre): rpm-macros-java
BuildRequires: maven-local
BuildRequires: java-21-openjdk-devel
BuildRequires: paranamer
BuildRequires: jakarta-annotations
BuildRequires: atinject-javax
BuildRequires: junit
BuildRequires: jmock-junit4
BuildRequires: xstream
BuildRequires: xpp3-minimal
BuildRequires: objectweb-asm

%description
PicoContainer instantiates and wires Java components using dependency injection.

%package parent
Summary: Maven reactor parent POM for PicoContainer
Group: Development/Java

%description parent
This package contains the Maven parent POM for the PicoContainer modules.

%package root
Summary: Maven root POM for PicoContainer
Group: Development/Java

%description root
This package contains the root Maven POM inherited by the reactor parent.

%prep
%setup
%autopatch -p1

%pom_disable_module gems pico
%pom_disable_module tck pico

# Offline builds do not publish artifacts or deploy the project site.
%pom_remove_plugin org.sonatype.central:central-publishing-maven-plugin
%pom_remove_plugin :maven-release-plugin pom.xml pico/pom.xml
%pom_xpath_remove 'pom:build/pom:extensions' pico/pom.xml

# Link to the separately packaged Paranamer library.
%pom_remove_plugin :maven-shade-plugin pico/container/pom.xml
%pom_xpath_remove \
    'pom:dependencyManagement/pom:dependencies/pom:dependency[pom:artifactId="paranamer"]/pom:optional' \
    pico/pom.xml
# Retain compiler debug tables for the Paranamer bytecode fallback.
%pom_remove_plugin com.thoughtworks.paranamer:paranamer-maven-plugin pico/pom.xml pico/container/pom.xml

%pom_xpath_set '//pom:dependency[pom:artifactId="jmock-junit4"]/pom:version' \
    2.12.0 pico/container/pom.xml

%mvn_package :picocontainer picocontainer
%mvn_package :picocontainer-parent parent
%mvn_package :picocontainer-root root

%build
%mvn_build -s -j

%install
%mvn_install

%files -f .mfiles-picocontainer
%doc pico/LICENSE.txt

%files parent -f .mfiles-parent
%doc pico/LICENSE.txt

%files root -f .mfiles-root
%doc pico/LICENSE.txt

%changelog
* Fri Nov 27 2026 Ivan Khanas <xeno@altlinux.org> 2.16-alt1
- Initial build for ALT.
