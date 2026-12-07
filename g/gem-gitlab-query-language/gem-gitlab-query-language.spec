%define        _unpackaged_files_terminate_build 1
%def_enable    check
%def_enable    doc
%define        gemname gitlab_query_language

Name:          gem-gitlab-query-language
Version:       0.43.0
Release:       alt1
Summary:       GitLab Query Language (GLQL) compiler for Ruby
License:       MIT
Group:         Development/Ruby
Url:           https://gitlab.com/gitlab-org/glql/-/tree/main/glql_rb
Vcs:           https://gitlab.com/gitlab-org/glql.git
Packager:      Vitaly Lipatov <lav@altlinux.ru>

# https://rubygems.org/downloads/gitlab_query_language-%version.gem
Source:        %name-%version.tar
Source1:       %name-development-%version.tar
Source2:       config.toml

BuildRequires(pre): rpm-build-ruby
BuildRequires: rpm-build-rust /proc clang-devel libruby-devel
BuildRequires: gem(rb_sys)
%if_enabled check
BuildRequires: gem(rspec)
%endif

%ruby_ignore_path_tokens vendor,target
# rb_sys only builds the extension; Sisyphus has 0.9.128
%ruby_use_gem_dependency rb_sys >= 0.9.128

%description
Ruby bindings to the GitLab Query Language (GLQL) compiler: GLQL queries are
compiled to GraphQL by the Rust glql crate built into a native extension.

%package doc
Summary:       GitLab Query Language (GLQL) compiler for Ruby documentation files
Group:         Development/Documentation
BuildArch:     noarch
Requires:      %name = %EVR

%description doc
GitLab Query Language (GLQL) compiler for Ruby documentation files.

%prep
%setup -a1
# the crates are vendored: build offline with them
mkdir -p .cargo
cat %SOURCE2 >> .cargo/config.toml

%build
export CARGO_NET_OFFLINE=true
%ruby_build

%install
%ruby_install
# the crates and the Rust sources are build inputs only
rm -rv %buildroot%ruby_gemlibdir/{vendor,ext} >/dev/null
rm -v %buildroot%ruby_gemlibdir/Cargo.lock

%check
# rspec puts the source lib first: give it the built extension
cp -v ext/gitlab_query_language/gitlab_query_language.so lib/gitlab_query_language/
ruby -Ilib -rrspec/core -e 'exit RSpec::Core::Runner.run(["spec"])'

%files
%doc README.md LICENSE
%ruby_gemspec
%ruby_gemlibdir
%ruby_gemextdir

%if_enabled doc
%files doc
%doc README.md
%ruby_gemdocdir
%endif

%changelog
* Thu Dec 03 2026 Vitaly Lipatov <lav@altlinux.ru> 0.43.0-alt1
- initial build for ALT Sisyphus
