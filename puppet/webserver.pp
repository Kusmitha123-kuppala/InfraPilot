InfraPilot - Apache Web Server Configuration

class infrapilot::webserver {
  # Install Apache web server
  package { 'apache2':
    ensure => installed,
  }

  # Create the website homepage
  file { '/var/www/html/index.html':
    ensure  => file,
    content => '<html><head><title>InfraPilot</title></head><body><h1>InfraPilot Web Server is Running</h1><p>Managed by Puppet Configuration Management</p></body></html>',
    require => Package['apache2'],
  }

  # Ensure Apache service is running and enabled
  service { 'apache2':
    ensure    => running,
    enable    => true,
    require   => Package['apache2'],
    subscribe => File['/var/www/html/index.html'],
  }

}
