package com.banking.service.dto;

import java.math.BigDecimal;

public record CustomerSummary (
        String customerId,
        String name,
        BigDecimal annualIncome,
        Integer creditScore,
        BigDecimal monthlyDebt,
        BigDecimal outstandingLoan
){
}
