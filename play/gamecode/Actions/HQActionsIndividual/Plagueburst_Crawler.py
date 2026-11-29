async def plagueburst_crawler(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card):
    if not player_owning_card.get_unique_given_pos(planet_pos, unit_pos):
        if player_owning_card.check_is_unit_at_pos(planet_pos, unit_pos):
            player_owning_card.assign_damage_to_pos(planet_pos, unit_pos, 2)
            self.queue_special_damage_begins_sound()
            self.action_cleanup()
    else:
        await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                          "Card is not a unique.")
