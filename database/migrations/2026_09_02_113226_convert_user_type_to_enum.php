<?php

use Illuminate\Database\Migrations\Migration;
use Illuminate\Database\Schema\Blueprint;
use Illuminate\Support\Facades\Schema;

return new class extends Migration
{
    public function up(): void
    {
        // The 'type' column already exists (added as a nullable string by
        // 2026_09_02_110703_add_user_details_to_users_table), so convert it
        // in place instead of adding it again.
        if (Schema::hasColumn('users', 'type')) {
            Schema::table('users', function (Blueprint $table) {
                $table->enum('type', ['realEstateAgent','independentRealEstateAgent','realEstateCompany','commercialAgent'])->default('realEstateAgent')->change();
            });
        } else {
            Schema::table('users', function (Blueprint $table) {
                $table->enum('type', ['realEstateAgent','independentRealEstateAgent','realEstateCompany','commercialAgent'])->default('realEstateAgent')->after('role');
            });
        }
    }

    public function down(): void
    {
        Schema::table('users', function (Blueprint $table) {
            $table->string('type')->nullable()->change();
        });
    }
};
