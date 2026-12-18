package com.banking.service.repository;

import com.banking.service.entity.Loan;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.data.jpa.repository.Query;
import org.springframework.data.repository.query.Param;

import java.math.BigDecimal;

public interface LoanRepository extends JpaRepository<Loan, String> {

    @Query(""" 
          SELECT COALESCE(SUM(l.outstandingBalance),0) FROM Loan l
          WHERE l.customer.customerId = :customerId""")
    BigDecimal getTotalOutstandingLoan(
            @Param("customerId") String customerId
    );
}
