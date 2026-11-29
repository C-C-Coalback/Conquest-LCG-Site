async def draining_cronos(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos):
        if primary_player.get_number() == game_update_string[1]:
            if planet_pos == og_pla:
                can_continue = True
                possible_interrupts = []
                if player_owning_card.name_player == primary_player.name_player:
                    possible_interrupts = secondary_player.intercept_check()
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
                    primary_player.increase_attack_of_unit_at_pos(planet_pos, unit_pos, 1, expiration="EOP")
                    primary_player.increase_health_of_unit_at_pos(planet_pos, unit_pos, 2, expiration="EOP")
                    self.mask_jain_zar_check_reactions(primary_player, secondary_player)
                    self.delete_reaction()
