%define _unpackaged_files_terminate_build 1

Name: lsp4j
Version: 1.0.0
Release: alt1

Summary: Java implementation of Language Server Protocol and Debug Adapter Protocol
License: EPL-2.0 OR BSD-3-Clause
Group: Development/Java
URL: https://github.com/eclipse-lsp4j/lsp4j
VCS: https://github.com/eclipse-lsp4j/lsp4j.git

BuildArch: noarch
Source0: %name-%version.tar
Source1: org.eclipse.lsp4j-%version-sources.jar
Source2: org.eclipse.lsp4j.debug-%version-sources.jar
Source3: lsp4j-alt-pom.xml
Source4: org.eclipse.lsp4j-%version.pom
Source5: org.eclipse.lsp4j.debug-%version.pom
Source6: org.eclipse.lsp4j.jsonrpc-%version.pom
Source7: org.eclipse.lsp4j.jsonrpc.debug-%version.pom

BuildRequires(pre): rpm-macros-java
BuildRequires: java-21-openjdk-devel
BuildRequires: maven-local
BuildRequires: unzip
BuildRequires: mvn(biz.aQute.bnd:bnd-maven-plugin)
BuildRequires: mvn(com.google.code.gson:gson)
BuildRequires: mvn(com.tngtech.archunit:archunit)
BuildRequires: mvn(junit:junit)
BuildRequires: mvn(org.apache.maven.plugins:maven-jar-plugin)
BuildRequires: mvn(org.apache.maven.surefire:surefire-junit4)
BuildRequires: mvn(org.eclipse.xtext:org.eclipse.xtext.xbase.lib)

%description
Java bindings for the Language Server Protocol.

%package debug
Summary: Java bindings for the Debug Adapter Protocol
Group: Development/Java

%description debug
Java bindings for the Debug Adapter Protocol.

%package jsonrpc
Summary: Java JSON-RPC infrastructure for LSP4J
Group: Development/Java

%description jsonrpc
Generic JSON-RPC implementation shared by the LSP and debugger bindings.

%package jsonrpc-debug
Summary: Debug Adapter Protocol transport for LSP4J
Group: Development/Java

%description jsonrpc-debug
JSON-RPC transport adapted to the Debug Adapter Protocol.

%javadoc_package

%prep
%setup -q
# The Maven release sources include upstream-generated Java for the two protocols.
unzip -qn %SOURCE1 '*.java' -d org.eclipse.lsp4j/src/main/java
unzip -qn %SOURCE2 '*.java' -d org.eclipse.lsp4j.debug/src/main/java
install -pm644 %SOURCE3 pom.xml
install -pm644 %SOURCE4 org.eclipse.lsp4j/pom.xml
install -pm644 %SOURCE5 org.eclipse.lsp4j.debug/pom.xml
install -pm644 %SOURCE6 org.eclipse.lsp4j.jsonrpc/pom.xml
install -pm644 %SOURCE7 org.eclipse.lsp4j.jsonrpc.debug/pom.xml
%mvn_package :lsp4j-alt-build __noinstall

%build
%mvn_build -s

%install
%mvn_install

%files -f .mfiles-org.eclipse.lsp4j

%files debug -f .mfiles-org.eclipse.lsp4j.debug

%files jsonrpc -f .mfiles-org.eclipse.lsp4j.jsonrpc
%doc LICENSE NOTICE

%files jsonrpc-debug -f .mfiles-org.eclipse.lsp4j.jsonrpc.debug

%changelog
* Tue Dec 01 2026 Ivan Khanas <xeno@altlinux.org> 1.0.0-alt1
- Initial build for ALT.
