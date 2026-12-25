%global app_name mprisence

Name:           mprisence
Version:        1.10.0
Release:        1%{?dist}
Summary:        Discord Rich Presence for MPRIS media players

License:        MIT
URL:            https://github.com/lazykern/mprisence
Source0:        https://github.com/lazykern/%{name}/archive/v%{version}/%{name}-%{version}.tar.gz

ExclusiveArch:  x86_64 aarch64

BuildRequires:  cargo
BuildRequires:  cmake
BuildRequires:  dbus-devel
BuildRequires:  gcc-c++
BuildRequires:  openssl-devel
BuildRequires:  pkgconfig
BuildRequires:  rust
BuildRequires:  systemd-rpm-macros

Requires:       dbus-libs
Requires:       openssl-libs

%description
A powerful Discord Rich Presence for MPRIS media players.
Reads MPRIS metadata over D-Bus and syncs it with Discord as Rich Presence.

%prep
%setup -q -n %{name}-%{version}

%build
cargo build --release

%install
install -Dpm 0755 target/release/%{name} %{buildroot}%{_bindir}/%{name}
install -Dpm 0644 config/config.example.toml %{buildroot}%{_sysconfdir}/%{name}/config.example.toml

# install and fix systemd user service path
install -Dpm 0644 mprisence.service %{buildroot}%{_userunitdir}/mprisence.service
sed -i 's|%h/.cargo/bin/mprisence|/usr/bin/mprisence|' %{buildroot}%{_userunitdir}/mprisence.service

install -Dpm 0644 LICENSE %{buildroot}%{_docdir}/%{name}/LICENSE

%post
%systemd_user_post mprisence.service

%preun
%systemd_user_preun mprisence.service

%postun
%systemd_user_postun mprisence.service

%files
%license %{_docdir}/%{name}/LICENSE
%doc README.md
%{_bindir}/%{name}
%config(noreplace) %{_sysconfdir}/%{name}/config.example.toml
%{_userunitdir}/mprisence.service
