async def tomb_blade_squadron(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos):
        if not reaction.chosen_first_card and not reaction.chosen_second_card:
            if game_update_string[1] == primary_player.get_number():
                if primary_player.get_card_given_pos(planet_pos, unit_pos).get_ability() == "Tomb Blade Squadron":
                    if not primary_player.get_card_given_pos(planet_pos, unit_pos).misc_ability_used:
                        primary_player.get_card_given_pos(planet_pos, unit_pos).misc_ability_used = True
                        reaction.chosen_first_card = True
                        reaction.misc_target_unit = (planet_pos, unit_pos)
                        primary_player.set_aiming_reticle_in_play(planet_pos, unit_pos, "blue")
        elif reaction.chosen_first_card and reaction.chosen_second_card:
            current_planet, current_pos = reaction.misc_target_unit
            if current_planet == planet_pos:
                if game_update_string[1] == "1":
                    player_being_hit = self.p1
                else:
                    player_being_hit = self.p2
                can_continue = True
                possible_interrupts = []
                if player_owning_card.name_player == primary_player.name_player:
                    possible_interrupts = secondary_player.intercept_check()
                if player_owning_card.name_player == secondary_player.name_player:
                    possible_interrupts = secondary_player.interrupt_cancel_target_check(
                        planet_pos, unit_pos, intercept_possible=True)
                    if secondary_player.get_immune_to_enemy_card_abilities(planet_pos, unit_pos):
                        can_continue = False
                        await self.send_update_message("Immune to enemy card abilities.")
                if possible_interrupts and can_continue:
                    can_continue = False
                    await self.send_update_message("Some sort of interrupt may be used.")
                    self.choices_available = possible_interrupts
                    self.choices_available.insert(0, "No Interrupt")
                    self.name_player_making_choices = secondary_player.name_player
                    self.choice_context = "Interrupt Effect?"
                    self.nullified_card_name = current_reaction
                    self.cost_card_nullified = 0
                    self.nullify_string = "/".join(game_update_string)
                    self.first_player_nullified = primary_player.name_player
                    self.nullify_context = "Reaction"
                if can_continue:
                    if player_being_hit.get_card_type_given_pos(planet_pos, unit_pos) != "Warlord":
                        player_being_hit.apply_negative_health_eop(planet_pos, unit_pos, 1)
                        primary_player.reset_aiming_reticle_in_play(current_planet, current_pos)
                        reaction.misc_target_unit = (-1, -1)
                        reaction.chosen_first_card = False
                        reaction.chosen_second_card = False
                        for i in range(7):
                            for j in range(primary_player.count_units_at_planet(i)):
                                if primary_player.get_ability_given_pos(i, j) == "Tomb Blade Squadron":
                                    if not primary_player.get_card_given_pos(i, j).misc_ability_used:
                                        if primary_player.count_reactions("Tomb Blade Squadron") < 2:
                                            self.create_reaction("Tomb Blade Squadron", primary_player.name_player,
                                                                 (int(primary_player.number), -1, -1))
                        for i in range(len(primary_player.headquarters)):
                            if primary_player.get_ability_given_pos(-2, i) == "Tomb Blade Squadron":
                                if not primary_player.headquarters[i].misc_ability_used:
                                    if primary_player.count_reactions("Tomb Blade Squadron") < 2:
                                        self.create_reaction("Tomb Blade Squadron", primary_player.name_player,
                                                             (int(primary_player.number), -1, -1))
                        self.mask_jain_zar_check_reactions(primary_player, secondary_player)
                        self.delete_reaction()
