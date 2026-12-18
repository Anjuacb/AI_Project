package com.banking.service.entity;

import jakarta.persistence.*;

import java.math.BigDecimal;

@Entity
@Table(name = "customers")
public class Customer {

    @Id
    @Column(name = "customer_id")
    private String customerId;

    @Column(name = "name")
    private String name;

    @Column(name = "annual_income")
    private BigDecimal annualIncome;

    @Column(name = "credit_score")
    private Integer creditScore;

    @Column(name = "monthly_debt")
    private BigDecimal monthlyDebt;

    public String getCustomerId() {
        return customerId;
    }

    public String getName() {
        return name;
    }

    public BigDecimal getAnnualIncome() {
        return annualIncome;
    }

    public Integer getCreditScore() {
        return creditScore;
    }

    public BigDecimal getMonthlyDebt() {
        return monthlyDebt;
    }
}
