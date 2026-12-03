<?php

use Illuminate\Database\Migrations\Migration;
use Illuminate\Database\Schema\Blueprint;
use Illuminate\Support\Facades\Schema;

return new class extends Migration
{
    public function up(): void
    {
        // Property model/controller use user_id (owner/agent), but no
        // migration ever created the column, so property creation failed
        // with a 500 on a fresh database.
        if (! Schema::hasColumn('properties', 'user_id')) {
            Schema::table('properties', function (Blueprint $table) {
                $table->foreignId('user_id')->nullable()->after('images')->constrained()->nullOnDelete();
            });
        }
    }

    public function down(): void
    {
        if (Schema::hasColumn('properties', 'user_id')) {
            Schema::table('properties', function (Blueprint $table) {
                $table->dropConstrainedForeignId('user_id');
            });
        }
    }
};
