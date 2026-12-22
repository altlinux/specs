%define _unpackaged_files_terminate_build 1

Name: olcut
Version: 5.3.1
Release: alt1

Summary: Configuration and utility libraries for Java applications
License: BSD-2-Clause
Group: Development/Java
URL: https://github.com/oracle/olcut
VCS: https://github.com/oracle/olcut.git
Source: %name-%version.tar
BuildArch: noarch

BuildRequires(pre): rpm-macros-java
BuildRequires: java-21-openjdk-devel
BuildRequires: maven-local
BuildRequires: protobuf-compiler
BuildRequires: python3
BuildRequires: jline4-builtins
BuildRequires: jline4-reader
BuildRequires: jline4-terminal
BuildRequires: jline4-terminal-jni
BuildRequires: mvn(com.fasterxml.jackson.core:jackson-core)
BuildRequires: mvn(com.fasterxml.jackson.core:jackson-databind)
BuildRequires: mvn(com.google.protobuf:protobuf-java)
BuildRequires: mvn(org.apache.maven.plugins:maven-enforcer-plugin)
BuildRequires: mvn(org.apache.maven.plugins:maven-javadoc-plugin)
BuildRequires: mvn(org.codehaus.mojo:templating-maven-plugin)
BuildRequires: mvn(org.junit.jupiter:junit-jupiter)
BuildRequires: mvn(org.ow2.asm:asm)
BuildRequires: mvn(org.ow2.asm:asm-tree)
BuildRequires: mvn(us.bpsm:edn-java)

%description
OLCUT provides configuration, provenance, interactive commands and utility
classes. This package contains the parent Maven POM.

%package core
Summary: OLCUT configuration and utility library
Group: Development/Java

%description core
The core configuration, provenance and utility APIs for Java applications.

%package config-json
Summary: JSON configuration support for OLCUT
Group: Development/Java

%description config-json
Read and write OLCUT configuration in JSON format.

%package config-edn
Summary: EDN configuration support for OLCUT
Group: Development/Java

%description config-edn
Read and write OLCUT configuration in Extensible Data Notation.

%package config-protobuf
Summary: Protocol Buffers configuration support for OLCUT
Group: Development/Java

%description config-protobuf
Read and write OLCUT configuration and provenance in Protocol Buffers format.

%package extras
Summary: Additional OLCUT tools
Group: Development/Java

%description extras
Java tools for working with compiled classes.

%package javadoc
Summary: API documentation for %name
Group: Development/Documentation

%description javadoc
API documentation for OLCUT modules.

%prep
%setup

%pom_xpath_set /pom:project/pom:version %version
for module in core config-json config-edn config-protobuf extras; do
    %pom_xpath_set /pom:project/pom:parent/pom:version %version "%name-$module"
done
%pom_remove_plugin :flatten-maven-plugin
%pom_remove_plugin :maven-deploy-plugin
%pom_remove_plugin :maven-site-plugin
%pom_remove_plugin -r :maven-assembly-plugin
%pom_remove_plugin -r :maven-source-plugin
%pom_change_dep -r org.jline:jline-terminal-jansi org.jline:jline-terminal-jni:4.4.6
%pom_xpath_set pom:properties/pom:jline.version 4.4.6
%pom_xpath_set pom:properties/pom:protobuf.version 4.36.2
%pom_xpath_set pom:properties/pom:jackson.version 2.22.4
%pom_xpath_set pom:properties/pom:jackson.databind.version 2.22.4
%pom_xpath_set pom:properties/pom:junit.version 5.14.4
%pom_xpath_set '/pom:project/pom:dependencies/pom:dependency[pom:groupId="org.ow2.asm"]/pom:version' 9.11.1 olcut-extras

%build
protobuf=olcut-config-protobuf/src/main
rm -r "$protobuf/java/com/oracle/labs/mlrg/olcut/config/protobuf/protos"
protoc -I "$protobuf/resources" --java_out="$protobuf/java" \
    "$protobuf/resources/olcut_proto.proto"
%mvn_package :olcut-core core
%mvn_package :olcut-config-json config-json
%mvn_package :olcut-config-edn config-edn
%mvn_package :olcut-config-protobuf config-protobuf
%mvn_package :olcut-extras extras
# The upstream NanoWatch test expects US digit grouping.
%mvn_build -s -- '-DargLine=-Duser.language.format=en -Duser.country.format=US'

%install
%mvn_install

%files -f .mfiles-olcut
%doc LICENSE.txt THIRD_PARTY_LICENSES.txt

%files core -f .mfiles-core

%files config-json -f .mfiles-config-json

%files config-edn -f .mfiles-config-edn

%files config-protobuf -f .mfiles-config-protobuf

%files extras -f .mfiles-extras

%files javadoc -f .mfiles-javadoc

%changelog
* Wed Dec 09 2026 Ivan Khanas <xeno@altlinux.org> 5.3.1-alt1
- Initial build for ALT.
