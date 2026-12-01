%define _unpackaged_files_terminate_build 1

Name: jetbrains-grazie-rule-engine
Version: 0.9.12
Release: alt1

Summary: Grazie Rule Engine for JetBrains IDEs
# The published source archives and POMs give no license declaration.
License: Unknown
Group: Development/Java
URL: https://packages.jetbrains.team/maven/p/grazi/grazie-platform-public/

Source: %name-%version.tar
Source1: reactor-pom.xml

BuildArch: noarch

BuildRequires(pre): rpm-macros-java
BuildRequires: java-21-openjdk-devel
# Select the NLP spell engine while Girar still sees Compat.
BuildRequires: jetbrains-grazie-nlp
BuildRequires: maven-local
BuildRequires: mvn(ai.grazie.gec:gec-util)
BuildRequires: mvn(ai.grazie.spell:gec-spell-engine-local)
BuildRequires: mvn(cloud.jetbrains.sdk.ml:jbai-ner-api)
BuildRequires: mvn(cloud.jetbrains.sdk.ml:jbai-tree-api)
BuildRequires: mvn(com.google.code.gson:gson)
BuildRequires: mvn(io.ktor:ktor-client-core-jvm)
BuildRequires: mvn(net.fellbaum:jemoji)
BuildRequires: mvn(one.util:streamex)
BuildRequires: mvn(org.apache.commons:commons-lang3)
BuildRequires: mvn(org.jetbrains:annotations)
BuildRequires: mvn(org.jetbrains.intellij.deps.languagetool:language-en)
BuildRequires: mvn(org.jetbrains.intellij.deps.languagetool:languagetool-core)
BuildRequires: mvn(org.jspecify:jspecify)
BuildRequires: mvn(org.slf4j:slf4j-api:2)

%description
Grazie grammar and style rules for English, German, Russian and Ukrainian.

%package core
Summary: Core Grazie rules and analysis API
Group: Development/Java

%description core
Common grammar and style rules and the APIs used by Grazie language modules.

%package rules-en
Summary: Grazie rules for English
Group: Development/Java

%description rules-en
English grammar and style rules for Grazie.

%package rules-de
Summary: Grazie rules for German
Group: Development/Java

%description rules-de
German grammar and style rules for Grazie.

%package rules-ru
Summary: Grazie rules for Russian
Group: Development/Java

%description rules-ru
Russian grammar and style rules for Grazie.

%package rules-uk
Summary: Grazie rules for Ukrainian
Group: Development/Java

%description rules-uk
Ukrainian grammar and style rules for Grazie.

%package rules-llm
Summary: Grazie Markdown analysis API
Group: Development/Java

%description rules-llm
API for language-model analysis of Markdown documents in JetBrains IDEs.

%prep
%setup
cp %SOURCE1 pom.xml
%pom_remove_dep io.ktor:ktor-bom engine rules-{core,en,de,ru,uk,llm}
%pom_change_dep org.languagetool:languagetool-core \
    org.jetbrains.intellij.deps.languagetool:languagetool-core:6.8.28 \
    rules-core
%pom_change_dep org.languagetool:language-en \
    org.jetbrains.intellij.deps.languagetool:language-en:6.8.28 rules-core

# Use the packaged Ktor API and declare the libraries used by the sources.
%pom_remove_dep ai.grazie:grazie-rules-core rules-llm
%pom_change_dep io.ktor:ktor-client-core-jvm \
    io.ktor:ktor-client-core-jvm:3.6.1 rules-llm
%pom_add_dep org.apache.commons:commons-lang3:3.20.0 rules-llm
%pom_add_dep org.jetbrains:annotations:26.0.2 rules-llm

%mvn_package :grazie-rule-engine-reactor __noinstall
%mvn_package :grazie-rules-core core
%mvn_package :grazie-rules-en rules-en
%mvn_package :grazie-rules-de rules-de
%mvn_package :grazie-rules-ru rules-ru
%mvn_package :grazie-rules-uk rules-uk
%mvn_package :grazie-rules-llm rules-llm

%build
%mvn_build -j -- -Dmaven.compiler.release=21

%install
%mvn_install

%files -f .mfiles
%files core -f .mfiles-core
%files rules-en -f .mfiles-rules-en
%files rules-de -f .mfiles-rules-de
%files rules-ru -f .mfiles-rules-ru
%files rules-uk -f .mfiles-rules-uk
%files rules-llm -f .mfiles-rules-llm

%changelog
* Fri Nov 27 2026 Ivan Khanas <xeno@altlinux.org> 0.9.12-alt1
- Initial build for ALT.
