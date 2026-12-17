async def erupting_aberrants(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos):
        if player_owning_card.get_card_type_given_pos(planet_pos, unit_pos) == "Army":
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
                has_attachments = False
                if player_owning_card.get_card_given_pos(planet_pos, unit_pos):
                    has_attachments = True
                if player_owning_card.name_player == secondary_player.name_player:
                    if secondary_player.get_ability_given_pos(
                            planet_pos, unit_pos) == "Flayed Ones Revenants":
                        self.create_reaction("Flayed Ones Revenants", secondary_player.name_player,
                                             (int(secondary_player.number), planet_pos, -1))
                player_owning_card.destroy_card_in_play(planet_pos, unit_pos)
                card = self.preloaded_find_card("Erupting Aberrants")
                if player_owning_card.add_card_to_planet(card, planet_pos) != -1:
                    last_element_index = player_owning_card.count_units_at_planet(planet_pos) - 1
                    player_owning_card.get_card_given_pos(planet_pos, last_element_index).name_owner = \
                        primary_player.name_player
                    if has_attachments:
                        primary_player.spend_resources(1)
                    primary_player.cards.remove("Erupting Aberrants")
                    if primary_player.search_hand_for_card("Erupting Aberrants"):
                        self.game.create_reaction("Erupting Aberrants", primary_player.name_player,
                                                  (int(primary_player.number), -1, -1))
                self.delete_reaction()
        else:
            await self.send_mistarget_message(primary_player.name_player, "Invalid Target", current_reaction + " can only target army units.")
