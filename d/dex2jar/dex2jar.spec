%define _unpackaged_files_terminate_build 1

Name: dex2jar
Version: 2.4.39
Release: alt1

Summary: Java libraries and tools for Android DEX files
License: Apache-2.0
Group: Development/Java
URL: https://github.com/ThexXTURBOXx/dex2jar
VCS: https://github.com/ThexXTURBOXx/dex2jar.git
Source: %name-%version.tar
Patch0: dex2jar-system-java.patch
Patch1: dex2jar-java11.patch
Patch2: dex2jar-d8-tests.patch
BuildArch: noarch

BuildRequires(pre): rpm-macros-gradle
BuildRequires(pre): rpm-macros-java
BuildRequires: java-21-openjdk-devel
BuildRequires: xgradle
BuildRequires: mvn(com.android.tools:r8)
BuildRequires: mvn(com.android.tools.smali:smali-baksmali)
BuildRequires: mvn(org.antlr:antlr)
BuildRequires: mvn(org.antlr:antlr-runtime)
BuildRequires: mvn(org.antlr:antlr4)
BuildRequires: mvn(org.antlr:antlr4-runtime)
BuildRequires: mvn(org.apache.commons:commons-compress)
BuildRequires: mvn(org.junit.jupiter:junit-jupiter)
BuildRequires: mvn(org.junit.platform:junit-platform-launcher)
BuildRequires: mvn(org.ow2.asm:asm)
BuildRequires: mvn(org.ow2.asm:asm-commons)
BuildRequires: mvn(org.ow2.asm:asm-tree)
BuildRequires: mvn(org.ow2.asm:asm-util)

%description
Dex2jar provides Android DEX readers, writers and translators. This
package contains the upstream aggregate artifact for its Java modules.

%package base-cmd
Summary: Command-line support for dex2jar
Group: Development/Java

%description base-cmd
Shared command-line parsing and file utilities.

%package jasmin
Summary: Jasmin assembler support for dex2jar
Group: Development/Java

%description jasmin
The dex2jar parser and assembler for Jasmin bytecode syntax.

%package smali
Summary: Smali assembler and disassembler for dex2jar
Group: Development/Java

%description smali
The dex2jar library for reading and writing Smali syntax.

%package ir
Summary: Intermediate representation for dex2jar
Group: Development/Java

%description ir
Intermediate representation and transformations used by the translator.

%package reader-api
Summary: Visitor API for DEX readers
Group: Development/Java

%description reader-api
Common classes and visitor API for parsing Android DEX files.

%package reader
Summary: Android DEX reader
Group: Development/Java

%description reader
The parser for Android DEX files.

%package writer
Summary: Android DEX writer
Group: Development/Java

%description writer
The library for generating Android DEX files.

%package translator
Summary: Translator from Android DEX to Java classfiles
Group: Development/Java

%description translator
The translator from Android DEX bytecode to JVM classfiles.

%package tools
Summary: Android DEX tools
Group: Development/Java

%description tools
Java command classes for DEX files, including Jar2Dex backed by D8.

%package javadoc
Summary: API documentation for %name
Group: Development/Documentation

%description javadoc
API documentation for the dex2jar modules.

%prep
%setup
%autopatch -p1
conventions=buildSrc/src/main/groovy/dex2jar.build-conventions.gradle
sed -i '/^[[:space:]]*withSourcesJar()/d' "$conventions"
sed -i "/^javadoc {$/a\\    options.addStringOption('Xdoclint:none', '-quiet')" "$conventions"

%build
%gradle_publish -Pversion=%version

%install
%mvn_package :dex2jar
%mvn_package :d2j-base-cmd base-cmd
%mvn_package :d2j-jasmin jasmin
%mvn_package :d2j-smali smali
%mvn_package :dex-ir ir
%mvn_package :dex-reader-api reader-api
%mvn_package :dex-reader reader
%mvn_package :dex-writer writer
%mvn_package :dex-translator translator
%mvn_package :dex-tools tools
%gradle_register
%gradle_register_javadoc
%gradle_install

%check
%gradle_check -Pversion=%version

%files -f .mfiles
%doc LICENSE.txt NOTICE.txt

%files base-cmd -f .mfiles-base-cmd

%files jasmin -f .mfiles-jasmin

%files smali -f .mfiles-smali

%files ir -f .mfiles-ir

%files reader-api -f .mfiles-reader-api

%files reader -f .mfiles-reader

%files writer -f .mfiles-writer

%files translator -f .mfiles-translator

%files tools -f .mfiles-tools

%files javadoc -f .mfiles-javadoc

%changelog
* Wed Dec 09 2026 Ivan Khanas <xeno@altlinux.org> 2.4.39-alt1
- Initial build for ALT.
