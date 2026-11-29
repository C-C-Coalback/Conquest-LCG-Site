async def whirling_death(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card):
    if player_owning_card.misc_counter < 5:
        if not player_owning_card.get_unique_given_pos(planet_pos, unit_pos):
            can_continue = True
            if player_owning_card.name_player == secondary_player.name_player:
                if player_owning_card.get_immune_to_enemy_events(planet_pos, unit_pos, power=True):
                    can_continue = False
            else:
                if player_owning_card.get_ability_given_pos(planet_pos, unit_pos) == "Frenzied Bloodthirster":
                    can_continue = False
            if can_continue:
                player_owning_card.destroy_card_in_play(planet_pos, unit_pos)
                player_owning_card.misc_counter += 1
                if primary_player.misc_counter == 5 and secondary_player.misc_counter == 5:
                    self.action_cleanup()
