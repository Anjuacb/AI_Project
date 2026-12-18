package com.banking.service.service;

import com.banking.service.dto.CustomerSummary;
import com.banking.service.entity.Customer;
import com.banking.service.repository.CustomerRepository;
import com.banking.service.repository.LoanRepository;
import org.springframework.transaction.annotation.Transactional;
import org.springframework.stereotype.Service;

import java.math.BigDecimal;

@Service
public class CustomerService {

    private final CustomerRepository customerRepository;

    private final LoanRepository loanRepository;

    public CustomerService(
           CustomerRepository customerRepository, LoanRepository loanRepository)
    {
        this.customerRepository = customerRepository;
        this.loanRepository = loanRepository;
    }

    @Transactional(readOnly = true)
    public CustomerSummary getCustomerSummary(String customerId) {
        Customer customer = customerRepository
                .findById(customerId)
                .orElseThrow(() -> new IllegalArgumentException("Customer not found: " + customerId));

        BigDecimal outstandingLoan = loanRepository.getTotalOutstandingLoan(customerId);

        return new CustomerSummary(
                customer.getCustomerId(), customer.getName(), customer.getAnnualIncome(),
                customer.getCreditScore(), customer.getMonthlyDebt(), outstandingLoan
        );

    }

}
