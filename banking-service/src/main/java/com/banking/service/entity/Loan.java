package com.banking.service.entity;

import jakarta.persistence.*;

import java.math.BigDecimal;

@Entity
@Table(name="loans")
public class Loan {

    @Id
    @Column(name = "loan_id")
    private String loanId;

//  @ManyToOne(fetch = FetchType.LAZY)  tells your database framework (like Spring Data JPA / Hibernate)
//  not to load related data until you actually ask for it.
    @ManyToOne(fetch = FetchType.LAZY)
    @JoinColumn(name = "customer_id")
    private Customer customer;

    @Column(name = "loan_type")
    private String loanType;

    @Column(name = "principal")
    private BigDecimal principal;

    @Column(name = "outstanding_balance")
    private BigDecimal outstandingBalance;

    @Column(name= "interest_rate")
    private BigDecimal interestRate;

    @Column(name = "monthly_payment")
    private BigDecimal monthlyPayment;

    @Column(name = "status")
    private String status;

    public String getLoanId(){
        return loanId;
    }

    public BigDecimal getOutstandingBalance(){
        return outstandingBalance;
    }


}
