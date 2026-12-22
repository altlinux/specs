%define _unpackaged_files_terminate_build 1

Name: lisa
Version: 1.0
Release: alt1
Summary: Library for static analysis based on abstract interpretation
License: MIT
Group: Development/Java
URL: https://lisa-analyzer.github.io/
VCS: https://github.com/lisa-analyzer/lisa.git

Source: %name-%version.tar
Patch0: 0001-Give-EqualsVerifier-valid-external-set-test-data.patch
Patch1: 0002-Build-and-test-LiSA-with-the-distribution-Java-libra.patch
Patch2: 0003-system-lisa-html-assets.patch
Patch3: 0005-lisa-system-graphviz-wasm.patch

BuildArch: noarch
ExclusiveArch: x86_64 aarch64

BuildRequires(pre): rpm-macros-gradle
BuildRequires(pre): rpm-macros-java
BuildRequires: java-21-openjdk-devel
BuildRequires: xgradle
BuildRequires: d3
BuildRequires: d3-graphviz
BuildRequires: hpcc-js-wasm-graphviz
BuildRequires: mvn(com.fasterxml.jackson.core:jackson-databind)
BuildRequires: mvn(commons-io:commons-io)
BuildRequires: mvn(guru.nidi:graphviz-java)
BuildRequires: mvn(joda-time:joda-time)
BuildRequires: mvn(nl.jqno.equalsverifier:equalsverifier)
BuildRequires: mvn(org.antlr:antlr4)
BuildRequires: mvn(org.antlr:antlr4-runtime)
BuildRequires: mvn(org.apache.commons:commons-collections4)
BuildRequires: mvn(org.apache.commons:commons-lang3)
BuildRequires: mvn(org.apache.commons:commons-text)
BuildRequires: mvn(org.apache.logging.log4j:log4j-api)
BuildRequires: mvn(org.apache.logging.log4j:log4j-core)
BuildRequires: mvn(org.jacoco:org.jacoco.agent::runtime:)
BuildRequires: junit6
BuildRequires: junit6-platform-launcher
BuildRequires: mvn(org.reflections:reflections)
BuildRequires: mvn(org.thymeleaf:thymeleaf)

%description
LiSA provides an extensible program representation and an abstract
interpretation engine for implementing static program analyses.

%package analyses
Summary: Static analyses implemented with LiSA
Group: Development/Java

%description analyses
Reference analyses, abstract domains and data flow algorithms for LiSA.

%package program
Summary: Program representation and types for LiSA
Group: Development/Java

%description program
Common program model, control flow and type implementations for LiSA
frontends.

%package imp
Summary: IMP language frontend for LiSA
Group: Development/Java

%description imp
Parser and frontend for LiSA's example imperative programming language.

%package html
Summary: Interactive HTML graph assets for LiSA
Group: Development/Java
Requires: %name = %EVR
Requires: d3
Requires: d3-graphviz
Requires: hpcc-js-wasm-graphviz

%description html
System JavaScript assets for interactive LiSA graph exports.

%package javadoc
Summary: API documentation for LiSA
Group: Development/Documentation

%description javadoc
API documentation for LiSA and its analyses and frontend modules.

%prep
%setup
%autopatch -p1

%build
cd lisa
%gradle_publish

%install
cd lisa
%mvn_package :lisa-sdk
%mvn_package :lisa-analyses analyses
%mvn_package :lisa-program program
%mvn_package :lisa-imp imp
%gradle_register
%gradle_register_javadoc
%gradle_install
assets=%buildroot%_datadir/javascript/lisa
install -d "$assets"
ln -s %_datadir/javascript/d3/d3.min.js "$assets/d3.v7.min.js"
ln -s %_datadir/javascript/d3-graphviz/d3-graphviz.min.js "$assets/d3-graphviz.min.js"
ln -s %_datadir/javascript/hpcc-js-wasm-graphviz/graphviz.min.js "$assets/graphviz.min.js"

%check
cd lisa
export JAVA_TOOL_OPTIONS="-Dlisa.html.assets=%buildroot%_datadir/javascript/lisa"
%gradle_check

%files -f lisa/.mfiles
%doc LICENSE

%files analyses -f lisa/.mfiles-analyses

%files program -f lisa/.mfiles-program

%files imp -f lisa/.mfiles-imp

%files html
%_datadir/javascript/lisa

%files javadoc -f lisa/.mfiles-javadoc

%changelog
* Wed Dec 09 2026 Ivan Khanas <xeno@altlinux.org> 1.0-alt1
- Initial build for ALT.
