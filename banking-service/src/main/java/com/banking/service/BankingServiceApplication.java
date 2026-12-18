package com.banking.service;

import com.banking.service.service.CustomerService;
import org.springframework.boot.CommandLineRunner;
import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;
import org.springframework.context.annotation.Bean;

@SpringBootApplication
public class BankingServiceApplication {

	public static void main(String[] args) {
		SpringApplication.run(BankingServiceApplication.class, args);
	}

//	@Bean is a label that tells Spring to create, store, and manage a specific object
//	so you don't have to build it manually every time you need it.
	@Bean
//	CommandLineRunner Spring Boot automatically executes this component after the application context has started.
	CommandLineRunner testBankingService(CustomerService customerService){
		return args ->{
			System.out.println(customerService.getCustomerSummary("C1001"));
			System.out.println(customerService.getCustomerSummary("C1002"));
			System.out.println((customerService.getCustomerSummary("C1003")));
		};
	}

}
