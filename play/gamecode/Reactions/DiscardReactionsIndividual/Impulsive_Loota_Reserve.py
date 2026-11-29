from ...Phases import DeployPhase

async def impulsive_loota_reserve(self, name, game_update_string, primary_player, secondary_player, chosen_discard, pos_discard, reaction, current_reaction):
    if chosen_discard == int(primary_player.number):
        if reaction.chosen_first_card:
            card = primary_player.get_card_in_discard(pos_discard)
            if card.get_card_type() == "Attachment" and \
                    (card.get_name() in primary_player.cards_recently_discarded):
                if not card.planet_attachment:
                    planet_pos, unit_pos = reaction.misc_target_unit
                    self.card_to_deploy = card
                    new_game_update_string = ["IN_PLAY", primary_player.number, str(planet_pos), str(unit_pos)]
                    await DeployPhase.deploy_card_routine_attachment(self, name, new_game_update_string)
